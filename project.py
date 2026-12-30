"""Evidence Review Crew: fictional document checks using actual CrewAI tools and tasks."""
from __future__ import annotations
import argparse
import json
import os
import tempfile
from typing import Any, Literal

# Keep SDK integrations and telemetry offline before import.
os.environ.update({"OTEL_SDK_DISABLED":"true","CREWAI_DISABLE_TELEMETRY":"true",
                   "CREWAI_TRACING_ENABLED":"false","LITELLM_OFFLINE_MODE":"true",
                   "LITELLM_LOCAL_MODEL_COST_MAP":"True",
                   "LITELLM_LOCAL_ANTHROPIC_BETA_HEADERS":"true",
                   "LANGSMITH_TRACING":"false","ANONYMIZED_TELEMETRY":"false"})

from crewai import Agent, Task, Crew, Process
from crewai.llms.base_llm import BaseLLM
from crewai.tools import tool
from pydantic import BaseModel, Field, ValidationError

# These are made-up, non-personal records, not actual compliance files.
CASES={
 "complete":{"case_id":"LAB-001","retention_days":21,"access_owner":True,"deletion_test":"verified",
             "evidence_id":"E-001"},
 "gap":{"case_id":"LAB-002","retention_days":45,"access_owner":False,"deletion_test":"missing",
        "evidence_id":"E-002"},
 "borderline":{"case_id":"LAB-003","retention_days":30,"access_owner":True,"deletion_test":"missing",
               "evidence_id":"E-003"},
}
POLICY_ID="SYNTHETIC-RETENTION-1"

class Report(BaseModel):
    case_id:str
    policy_id:str
    evidence_id:str
    status:Literal["ready_for_review","needs_remediation"]
    findings:list[str]
    recommendations:list[str]
    human_review_required:Literal[True]

def policy_result(e:dict)->dict:
    """A deterministic toy policy evaluation; no legal or regulatory assertion."""
    findings=[]; recommendations=[]
    if e["retention_days"]>30:
        findings.append("retention_exceeds_30_days")
        recommendations.append("Review and shorten the fictional retention period.")
    if not e["access_owner"]:
        findings.append("access_owner_missing")
        recommendations.append("Assign an accountable access owner.")
    if e["deletion_test"]!="verified":
        findings.append("deletion_test_not_verified")
        recommendations.append("Obtain an independently verified deletion test record.")
    return {"case_id":e["case_id"],"policy_id":POLICY_ID,"evidence_id":e["evidence_id"],
            "status":"needs_remediation" if findings else "ready_for_review",
            "findings":findings,"recommendations":recommendations or ["Request final human review."],
            "human_review_required":True}

class FixtureLLM(BaseLLM):
    """Explicit finite deterministic ReAct fixture, never a provider or real model."""
    replies:list[str]=Field(default_factory=list)
    calls:list[Any]=Field(default_factory=list)
    def call(self,messages,tools=None,callbacks=None,available_functions=None,
             from_task=None,from_agent=None,response_model=None,**kwargs):
        self.calls.append(messages)
        if not self.replies:raise RuntimeError("Offline model fixture exhausted")
        return self.replies.pop(0)
    async def acall(self,*a,**kw):return self.call(*a,**kw)
    def supports_function_calling(self):return False
    def supports_stop_words(self):return True
    def get_context_window_size(self):return 8192

def verify_report(report:Report,evidence:dict)->None:
    # Independent deterministic verifier trusts source evidence, not crew's prose.
    if report.model_dump()!=policy_result(evidence):
        raise ValueError("Report does not match the toy policy and source evidence")

def review(case:str,*,tamper:bool=False)->dict:
    if case not in CASES:raise ValueError(f"unknown synthetic case: {case}")
    e=CASES[case].copy()
    tool_log=[]
    @tool("fetch_case_evidence")
    def fetch_case_evidence(case_id:str)->str:
        """Read one fictional record by its exact case ID; no external data or network."""
        tool_log.append({"tool":"fetch_case_evidence","case_id":case_id})
        if case_id!=e["case_id"]:return json.dumps({"error":"case not found"})
        return json.dumps(e,sort_keys=True)
    @tool("evaluate_toy_policy")
    def evaluate_toy_policy(case_id:str)->str:
        """Evaluate synthetic retention, ownership and deletion proof for the selected fictional record."""
        tool_log.append({"tool":"evaluate_toy_policy","case_id":case_id})
        if case_id!=e["case_id"]:return json.dumps({"error":"case not found"})
        return json.dumps(policy_result(e),sort_keys=True)
    expected=policy_result(e)
    final=dict(expected)
    if tamper:final["status"]="ready_for_review" if expected["status"]=="needs_remediation" else "needs_remediation"
    def agent(role,goal,backstory,replies,tools=()):
        return Agent(role=role,goal=goal,backstory=backstory,
                     llm=FixtureLLM(model="fixture-local",replies=replies),
                     tools=list(tools),allow_delegation=False,verbose=False,max_iter=4)
    action1=f"Thought: Retrieve the specific fictional record.\nAction: fetch_case_evidence\nAction Input: {json.dumps({'case_id':e['case_id']})}"
    action2=f"Thought: Apply the toy policy to the same case.\nAction: evaluate_toy_policy\nAction Input: {json.dumps({'case_id':e['case_id']})}"
    collector=agent("Evidence collector","Retrieve the exact case","Works only with fictional records.",
                    [action1,"Final Answer: "+json.dumps(e,sort_keys=True)],[fetch_case_evidence])
    reviewer=agent("Policy reviewer","Apply the toy rule set","Checks deterministic fictional evidence.",
                   [action2,"Final Answer: "+json.dumps(expected,sort_keys=True)],[evaluate_toy_policy])
    writer=agent("Report assembler","Produce structured recommendations for a human",
                 "Never certifies real compliance.",["Final Answer: "+json.dumps(final,sort_keys=True)])
    t1=Task(description=f"Use fetch_case_evidence to read {e['case_id']}, return exact JSON.",expected_output="Evidence JSON",agent=collector)
    t2=Task(description=f"Use evaluate_toy_policy to check {e['case_id']}, preserve findings and evidence ID.",expected_output="Toy policy JSON",agent=reviewer,context=[t1])
    t3=Task(description="Assemble the final evidence-grounded report as JSON for human review.",expected_output="Structured report JSON",agent=writer,context=[t1,t2],output_pydantic=Report)
    with tempfile.TemporaryDirectory(prefix="evidence-crew-") as store:
        previous=os.environ.get("CREWAI_STORAGE_DIR")
        os.environ["CREWAI_STORAGE_DIR"]=store
        try:
            crew=Crew(agents=[collector,reviewer,writer],tasks=[t1,t2,t3],process=Process.sequential,
                      memory=False,verbose=False,cache=False)
            result=crew.kickoff()
        finally:
            if previous is None:os.environ.pop("CREWAI_STORAGE_DIR",None)
            else:os.environ["CREWAI_STORAGE_DIR"]=previous
    if len(result.tasks_output)!=3:raise RuntimeError("Missing handoff")
    report=result.pydantic
    if not isinstance(report,Report):raise ValueError("Crew did not produce a typed report")
    verify_report(report,e)
    # Prove the framework actually called tools and forwarded observed content.
    if [x["tool"] for x in tool_log]!=["fetch_case_evidence","evaluate_toy_policy"]:
        raise RuntimeError("Expected both local tools in order")
    if any(x["case_id"]!=e["case_id"] for x in tool_log):
        raise RuntimeError("Wrong evidence selected")
    if not (e["evidence_id"] in str(reviewer.llm.calls) and expected["status"] in str(writer.llm.calls)):
        raise RuntimeError("Expected upstream task content missing from model fixture prompts")
    return {"report":report.model_dump(),"tool_log":tool_log,
            "task_outputs":[o.raw for o in result.tasks_output],"model_calls":{
                "collector":len(collector.llm.calls),"reviewer":len(reviewer.llm.calls),"writer":len(writer.llm.calls)},
            "handoff_verified":True,"mode":"deterministic local fixture; no real compliance or LLM inference"}

def main()->None:
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--case",choices=[*CASES,"all"],default="all")
    args=p.parse_args()
    rows=[review(c) for c in (list(CASES) if args.case=="all" else [args.case])]
    print(json.dumps({"cases":rows},indent=2))
if __name__=="__main__":main()
