import json
import os
from datetime import datetime
from xmlrpc.client import ServerProxy

from executar_casos import CASES, PRE, ROOT

url = os.environ.get("TESTLINK_URL", "http://127.0.0.1:8766/lib/api/xmlrpc/v1/xmlrpc.php")
key = os.environ["TESTLINK_KEY"]
api = ServerProxy(url)
source = json.loads((ROOT / "resultado-http.json").read_text(encoding="utf-8"))
results = source["casos"]
assert [item["titulo"] for item in results] == [case[0] for case in CASES]
stamp = datetime.now().strftime("%y%m%d%H%M%S")
prefix = "QA" + stamp
project = "Inclusão de Usuários " + stamp
plan = "Aceitação"
build = "Referencia-1.0"


def call(method, **data):
    response = getattr(api.tl, method)({"devKey": key, **data})
    if isinstance(response, list):
        if not response:
            raise RuntimeError(f"{method} retornou uma lista vazia")
        response = response[0]
    if not isinstance(response, dict) or "code" in response or response.get("status") is False:
        raise RuntimeError(f"{method}: {response}")
    return response


project_id = int(call("createTestProject", testprojectname=project, testcaseprefix=prefix)["id"])
suite_id = int(call("createTestSuite", testprojectid=project_id, testsuitename="Inclusão de Usuários",
                    details="Casos completos da Atividade Avaliativa 01.")["id"])
plan_id = int(call("createTestPlan", testprojectname=project, testplanname=plan)["id"])
build_id = int(call("createBuild", testplanid=plan_id, buildname=build)["id"])
evidence = {"projeto": project, "id_projeto": project_id, "id_suite": suite_id,
            "plano": plan, "id_plano": plan_id, "build": build, "id_build": build_id, "casos": []}

for order, ((title, goal, steps), case) in enumerate(zip(CASES, results), 1):
    test = call("createTestCase", testprojectid=project_id, testsuiteid=suite_id,
                testcasename=title, authorlogin=os.environ.get("TESTLINK_AUTHOR", "admin"),
                summary=goal, preconditions=PRE, executiontype=2, importance=3,
                steps=[{"step_number": i, "actions": action, "expected_results": expected,
                        "execution_type": 2} for i, (action, expected) in enumerate(steps, 1)])
    external_id = f"{prefix}-{test['additionalInfo']['external_id']}"
    call("addTestCaseToTestPlan", testprojectid=project_id, testplanid=plan_id,
         testcaseexternalid=external_id, version=1, executionorder=order)
    note = f"{source['executado_em']} | {case['observado']}"
    call("reportTCResult", testcaseexternalid=external_id, testplanid=plan_id,
         buildid=build_id, status=case["status"], notes=note)
    observed = call("getLastExecutionResult", testcaseexternalid=external_id, testplanid=plan_id)
    if observed["status"] != case["status"] or int(observed["build_id"]) != build_id:
        raise RuntimeError(f"Execução divergente para {external_id}")
    evidence["casos"].append({"caso_testlink": external_id, "titulo": title,
                              "id_execucao": observed["id"], "status": observed["status"],
                              "observado": case["observado"]})

data = json.dumps(evidence, ensure_ascii=False, indent=2)
(ROOT / "resultado-testlink.json").write_text(data + "\n", encoding="utf-8")
print(data)
