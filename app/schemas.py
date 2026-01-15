from pydantic import BaseModel, constr

class WebhookMessage(BaseModel):
    message_id: str
    from_msisdn: constr(regex=r"^\+\d+$")
    to_msisdn: constr(regex=r"^\+\d+$")
    ts: str
    text: str | None = None
