from pydantic import BaseModel
class QMSWriteRequest(BaseModel):
    system: str
    action: str
    data: dict
def gxp_tool_proxy(request: QMSWriteRequest) -> dict:
    if request.system in ["LIMS","Veeva","MES"] and request.action=="write":
        return {"status":"blocked","reason":"Direct QMS write blocked by harness - route to human review","requires_approval":True}
    return {"status":"allowed","audit_logged":True}
