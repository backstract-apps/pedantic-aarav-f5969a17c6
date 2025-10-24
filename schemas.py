from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Roles(BaseModel):
    role_name: Optional[str]=None
    description: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadRoles(BaseModel):
    role_name: Optional[str]=None
    description: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    role_id: Optional[int]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    phone: Optional[str]=None
    is_active: Optional[int]=None
    last_login_at: Optional[Any]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadUsers(BaseModel):
    role_id: Optional[int]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    phone: Optional[str]=None
    is_active: Optional[int]=None
    last_login_at: Optional[Any]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class LeadStatuses(BaseModel):
    status_name: Optional[str]=None
    description: Optional[str]=None
    sort_order: Optional[int]=None
    is_final: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadLeadStatuses(BaseModel):
    status_name: Optional[str]=None
    description: Optional[str]=None
    sort_order: Optional[int]=None
    is_final: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Campaigns(BaseModel):
    user_id: Optional[int]=None
    campaign_name: Optional[str]=None
    description: Optional[str]=None
    start_date: Optional[datetime.date]=None
    end_date: Optional[datetime.date]=None
    status: Optional[str]=None
    budget: Optional[float]=None
    target_audience: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadCampaigns(BaseModel):
    user_id: Optional[int]=None
    campaign_name: Optional[str]=None
    description: Optional[str]=None
    start_date: Optional[datetime.date]=None
    end_date: Optional[datetime.date]=None
    status: Optional[str]=None
    budget: Optional[float]=None
    target_audience: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Leads(BaseModel):
    assigned_user_id: Optional[int]=None
    campaign_id: Optional[int]=None
    status_id: Optional[int]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    company: Optional[str]=None
    email: Optional[str]=None
    phone: Optional[str]=None
    source_detail: Optional[str]=None
    priority: Optional[int]=None
    is_converted: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadLeads(BaseModel):
    assigned_user_id: Optional[int]=None
    campaign_id: Optional[int]=None
    status_id: Optional[int]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    company: Optional[str]=None
    email: Optional[str]=None
    phone: Optional[str]=None
    source_detail: Optional[str]=None
    priority: Optional[int]=None
    is_converted: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Interactions(BaseModel):
    lead_id: Optional[int]=None
    user_id: Optional[int]=None
    interaction_type: Optional[str]=None
    summary: Optional[str]=None
    interaction_date: Optional[Any]=None
    is_successful: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadInteractions(BaseModel):
    lead_id: Optional[int]=None
    user_id: Optional[int]=None
    interaction_type: Optional[str]=None
    summary: Optional[str]=None
    interaction_date: Optional[Any]=None
    is_successful: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True




class PostLeads(BaseModel):
    assigned_user_id: Optional[int]=None
    campaign_id: Optional[int]=None
    status_id: Optional[int]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    company: Optional[str]=None
    email: Optional[str]=None
    phone: Optional[str]=None
    source_detail: Optional[str]=None
    priority: Optional[int]=None
    is_converted: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostInteractions(BaseModel):
    lead_id: Optional[int]=None
    user_id: Optional[int]=None
    interaction_type: Optional[str]=None
    summary: Optional[str]=None
    interaction_date: Optional[str]=None
    is_successful: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutCampaignsId(BaseModel):
    id: Optional[int]=None
    user_id: Optional[int]=None
    campaign_name: Optional[str]=None
    description: Optional[str]=None
    start_date: Optional[Any]=None
    end_date: Optional[Any]=None
    status: Optional[str]=None
    budget: Optional[Any]=None
    target_audience: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutInteractionsId(BaseModel):
    id: Optional[int]=None
    lead_id: Optional[int]=None
    user_id: Optional[int]=None
    interaction_type: Optional[str]=None
    summary: Optional[str]=None
    interaction_date: Optional[str]=None
    is_successful: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    role_id: Optional[int]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    phone: Optional[str]=None
    is_active: Optional[int]=None
    last_login_at: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutRolesId(BaseModel):
    id: Optional[int]=None
    role_name: Optional[str]=None
    description: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostLeadStatuses(BaseModel):
    status_name: Optional[str]=None
    description: Optional[str]=None
    sort_order: Optional[int]=None
    is_final: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostRoles(BaseModel):
    role_name: Optional[str]=None
    description: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostCampaigns(BaseModel):
    user_id: Optional[int]=None
    campaign_name: Optional[str]=None
    description: Optional[str]=None
    start_date: Optional[Any]=None
    end_date: Optional[Any]=None
    status: Optional[str]=None
    budget: Optional[Any]=None
    target_audience: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutLeadsId(BaseModel):
    id: Optional[int]=None
    assigned_user_id: Optional[int]=None
    campaign_id: Optional[int]=None
    status_id: Optional[int]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    company: Optional[str]=None
    email: Optional[str]=None
    phone: Optional[str]=None
    source_detail: Optional[str]=None
    priority: Optional[int]=None
    is_converted: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Optional[int]=None
    role_id: Optional[int]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    phone: Optional[str]=None
    is_active: Optional[int]=None
    last_login_at: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutLeadStatusesId(BaseModel):
    id: Optional[int]=None
    status_name: Optional[str]=None
    description: Optional[str]=None
    sort_order: Optional[int]=None
    is_final: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True

