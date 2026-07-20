from pydantic import BaseModel, ConfigDict

class MerchItemBase(BaseModel):
    name: str
    group_name: str
    price: float
    stock: int

class MerchItemCreate(MerchItemBase):
    pass

class MerchItemResponse(MerchItemBase):
    id: int

    model_config = ConfigDict(from_attributes=True)
