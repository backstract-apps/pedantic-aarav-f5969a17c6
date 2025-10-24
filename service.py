from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


async def get_lead_statuses_id(db: Session, id: int):

    query = db.query(models.LeadStatuses)
    query = query.filter(and_(models.LeadStatuses.id == id))

    lead_statuses_one = query.first()

    lead_statuses_one = (
        (
            lead_statuses_one.to_dict()
            if hasattr(lead_statuses_one, "to_dict")
            else vars(lead_statuses_one)
        )
        if lead_statuses_one
        else lead_statuses_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"lead_statuses_one": lead_statuses_one},
    }
    return res


async def get_leads_id(db: Session, id: int):

    query = db.query(models.Leads)
    query = query.filter(and_(models.Leads.id == id))

    leads_one = query.first()

    leads_one = (
        (leads_one.to_dict() if hasattr(leads_one, "to_dict") else vars(leads_one))
        if leads_one
        else leads_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"leads_one": leads_one},
    }
    return res


async def post_leads(db: Session, raw_data: schemas.PostLeads):
    assigned_user_id: int = raw_data.assigned_user_id
    campaign_id: int = raw_data.campaign_id
    status_id: int = raw_data.status_id
    first_name: str = raw_data.first_name
    last_name: str = raw_data.last_name
    company: str = raw_data.company
    email: str = raw_data.email
    phone: str = raw_data.phone
    source_detail: str = raw_data.source_detail
    priority: int = raw_data.priority
    is_converted: int = raw_data.is_converted
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at

    record_to_be_added = {
        "email": email,
        "phone": phone,
        "company": company,
        "priority": priority,
        "last_name": last_name,
        "status_id": status_id,
        "created_at": created_at,
        "first_name": first_name,
        "updated_at": updated_at,
        "campaign_id": campaign_id,
        "is_converted": is_converted,
        "source_detail": source_detail,
        "assigned_user_id": assigned_user_id,
    }
    new_leads = models.Leads(**record_to_be_added)
    db.add(new_leads)
    db.commit()
    db.refresh(new_leads)
    leads_inserted_record = new_leads.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"leads_inserted_record": leads_inserted_record},
    }
    return res


async def delete_lead_statuses_id(db: Session, id: int):

    query = db.query(models.LeadStatuses)
    query = query.filter(and_(models.LeadStatuses.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        lead_statuses_deleted = record_to_delete.to_dict()
    else:
        lead_statuses_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"lead_statuses_deleted": lead_statuses_deleted},
    }
    return res


async def delete_leads_id(db: Session, id: int):

    query = db.query(models.Leads)
    query = query.filter(and_(models.Leads.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        leads_deleted = record_to_delete.to_dict()
    else:
        leads_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"leads_deleted": leads_deleted},
    }
    return res


async def get_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def delete_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def get_interactions_id(db: Session, id: int):

    query = db.query(models.Interactions)
    query = query.filter(and_(models.Interactions.id == id))

    interactions_one = query.first()

    interactions_one = (
        (
            interactions_one.to_dict()
            if hasattr(interactions_one, "to_dict")
            else vars(interactions_one)
        )
        if interactions_one
        else interactions_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"interactions_one": interactions_one},
    }
    return res


async def post_interactions(db: Session, raw_data: schemas.PostInteractions):
    lead_id: int = raw_data.lead_id
    user_id: int = raw_data.user_id
    interaction_type: str = raw_data.interaction_type
    summary: str = raw_data.summary
    interaction_date: str = raw_data.interaction_date
    is_successful: int = raw_data.is_successful
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at

    record_to_be_added = {
        "lead_id": lead_id,
        "summary": summary,
        "user_id": user_id,
        "created_at": created_at,
        "updated_at": updated_at,
        "is_successful": is_successful,
        "interaction_date": interaction_date,
        "interaction_type": interaction_type,
    }
    new_interactions = models.Interactions(**record_to_be_added)
    db.add(new_interactions)
    db.commit()
    db.refresh(new_interactions)
    interactions_inserted_record = new_interactions.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"interactions_inserted_record": interactions_inserted_record},
    }
    return res


async def get_roles_id(db: Session, id: int):

    query = db.query(models.Roles)
    query = query.filter(and_(models.Roles.id == id))

    roles_one = query.first()

    roles_one = (
        (roles_one.to_dict() if hasattr(roles_one, "to_dict") else vars(roles_one))
        if roles_one
        else roles_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"roles_one": roles_one},
    }
    return res


async def get_lead_statuses(db: Session):

    query = db.query(models.LeadStatuses)

    lead_statuses_all = query.all()
    lead_statuses_all = (
        [new_data.to_dict() for new_data in lead_statuses_all]
        if lead_statuses_all
        else lead_statuses_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"lead_statuses_all": lead_statuses_all},
    }
    return res


async def delete_roles_id(db: Session, id: int):

    query = db.query(models.Roles)
    query = query.filter(and_(models.Roles.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        roles_deleted = record_to_delete.to_dict()
    else:
        roles_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"roles_deleted": roles_deleted},
    }
    return res


async def put_campaigns_id(db: Session, raw_data: schemas.PutCampaignsId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    campaign_name: str = raw_data.campaign_name
    description: str = raw_data.description
    start_date: datetime.date = raw_data.start_date
    end_date: datetime.date = raw_data.end_date
    status: str = raw_data.status
    budget: float = raw_data.budget
    target_audience: str = raw_data.target_audience
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at

    query = db.query(models.Campaigns)
    query = query.filter(and_(models.Campaigns.id == id))
    campaigns_edited_record = query.first()

    if campaigns_edited_record:
        for key, value in {
            "id": id,
            "budget": budget,
            "status": status,
            "user_id": user_id,
            "end_date": end_date,
            "created_at": created_at,
            "start_date": start_date,
            "updated_at": updated_at,
            "description": description,
            "campaign_name": campaign_name,
            "target_audience": target_audience,
        }.items():
            setattr(campaigns_edited_record, key, value)

        db.commit()
        db.refresh(campaigns_edited_record)

        campaigns_edited_record = (
            campaigns_edited_record.to_dict()
            if hasattr(campaigns_edited_record, "to_dict")
            else vars(campaigns_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"campaigns_edited_record": campaigns_edited_record},
    }
    return res


async def get_interactions(db: Session):

    query = db.query(models.Interactions)

    interactions_all = query.all()
    interactions_all = (
        [new_data.to_dict() for new_data in interactions_all]
        if interactions_all
        else interactions_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"interactions_all": interactions_all},
    }
    return res


async def get_users(db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def get_leads(db: Session):

    query = db.query(models.Leads)

    leads_all = query.all()
    leads_all = (
        [new_data.to_dict() for new_data in leads_all] if leads_all else leads_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"leads_all": leads_all},
    }
    return res


async def put_interactions_id(db: Session, raw_data: schemas.PutInteractionsId):
    id: int = raw_data.id
    lead_id: int = raw_data.lead_id
    user_id: int = raw_data.user_id
    interaction_type: str = raw_data.interaction_type
    summary: str = raw_data.summary
    interaction_date: str = raw_data.interaction_date
    is_successful: int = raw_data.is_successful
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at

    query = db.query(models.Interactions)
    query = query.filter(and_(models.Interactions.id == id))
    interactions_edited_record = query.first()

    if interactions_edited_record:
        for key, value in {
            "id": id,
            "lead_id": lead_id,
            "summary": summary,
            "user_id": user_id,
            "created_at": created_at,
            "updated_at": updated_at,
            "is_successful": is_successful,
            "interaction_date": interaction_date,
            "interaction_type": interaction_type,
        }.items():
            setattr(interactions_edited_record, key, value)

        db.commit()
        db.refresh(interactions_edited_record)

        interactions_edited_record = (
            interactions_edited_record.to_dict()
            if hasattr(interactions_edited_record, "to_dict")
            else vars(interactions_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"interactions_edited_record": interactions_edited_record},
    }
    return res


async def get_roles(db: Session):

    query = db.query(models.Roles)

    roles_all = query.all()
    roles_all = (
        [new_data.to_dict() for new_data in roles_all] if roles_all else roles_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"roles_all": roles_all},
    }
    return res


async def get_campaigns(db: Session):

    query = db.query(models.Campaigns)

    campaigns_all = query.all()
    campaigns_all = (
        [new_data.to_dict() for new_data in campaigns_all]
        if campaigns_all
        else campaigns_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"campaigns_all": campaigns_all},
    }
    return res


async def get_campaigns_id(db: Session, id: int):

    query = db.query(models.Campaigns)
    query = query.filter(and_(models.Campaigns.id == id))

    campaigns_one = query.first()

    campaigns_one = (
        (
            campaigns_one.to_dict()
            if hasattr(campaigns_one, "to_dict")
            else vars(campaigns_one)
        )
        if campaigns_one
        else campaigns_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"campaigns_one": campaigns_one},
    }
    return res


async def post_users(db: Session, raw_data: schemas.PostUsers):
    role_id: int = raw_data.role_id
    first_name: str = raw_data.first_name
    last_name: str = raw_data.last_name
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    phone: str = raw_data.phone
    is_active: int = raw_data.is_active
    last_login_at: str = raw_data.last_login_at
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at

    record_to_be_added = {
        "email": email,
        "phone": phone,
        "role_id": role_id,
        "is_active": is_active,
        "last_name": last_name,
        "created_at": created_at,
        "first_name": first_name,
        "updated_at": updated_at,
        "last_login_at": last_login_at,
        "password_hash": password_hash,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def put_roles_id(db: Session, raw_data: schemas.PutRolesId):
    id: int = raw_data.id
    role_name: str = raw_data.role_name
    description: str = raw_data.description
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at

    query = db.query(models.Roles)
    query = query.filter(and_(models.Roles.id == id))
    roles_edited_record = query.first()

    if roles_edited_record:
        for key, value in {
            "id": id,
            "role_name": role_name,
            "created_at": created_at,
            "updated_at": updated_at,
            "description": description,
        }.items():
            setattr(roles_edited_record, key, value)

        db.commit()
        db.refresh(roles_edited_record)

        roles_edited_record = (
            roles_edited_record.to_dict()
            if hasattr(roles_edited_record, "to_dict")
            else vars(roles_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"roles_edited_record": roles_edited_record},
    }
    return res


async def post_lead_statuses(db: Session, raw_data: schemas.PostLeadStatuses):
    status_name: str = raw_data.status_name
    description: str = raw_data.description
    sort_order: int = raw_data.sort_order
    is_final: int = raw_data.is_final
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at

    record_to_be_added = {
        "is_final": is_final,
        "created_at": created_at,
        "sort_order": sort_order,
        "updated_at": updated_at,
        "description": description,
        "status_name": status_name,
    }
    new_lead_statuses = models.LeadStatuses(**record_to_be_added)
    db.add(new_lead_statuses)
    db.commit()
    db.refresh(new_lead_statuses)
    lead_statuses_inserted_record = new_lead_statuses.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"lead_statuses_inserted_record": lead_statuses_inserted_record},
    }
    return res


async def post_roles(db: Session, raw_data: schemas.PostRoles):
    role_name: str = raw_data.role_name
    description: str = raw_data.description
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at

    record_to_be_added = {
        "role_name": role_name,
        "created_at": created_at,
        "updated_at": updated_at,
        "description": description,
    }
    new_roles = models.Roles(**record_to_be_added)
    db.add(new_roles)
    db.commit()
    db.refresh(new_roles)
    roles_inserted_record = new_roles.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"roles_inserted_record": roles_inserted_record},
    }
    return res


async def post_campaigns(db: Session, raw_data: schemas.PostCampaigns):
    user_id: int = raw_data.user_id
    campaign_name: str = raw_data.campaign_name
    description: str = raw_data.description
    start_date: datetime.date = raw_data.start_date
    end_date: datetime.date = raw_data.end_date
    status: str = raw_data.status
    budget: float = raw_data.budget
    target_audience: str = raw_data.target_audience
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at

    record_to_be_added = {
        "budget": budget,
        "status": status,
        "user_id": user_id,
        "end_date": end_date,
        "created_at": created_at,
        "start_date": start_date,
        "updated_at": updated_at,
        "description": description,
        "campaign_name": campaign_name,
        "target_audience": target_audience,
    }
    new_campaigns = models.Campaigns(**record_to_be_added)
    db.add(new_campaigns)
    db.commit()
    db.refresh(new_campaigns)
    campaigns_inserted_record = new_campaigns.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"campaigns_inserted_record": campaigns_inserted_record},
    }
    return res


async def put_leads_id(db: Session, raw_data: schemas.PutLeadsId):
    id: int = raw_data.id
    assigned_user_id: int = raw_data.assigned_user_id
    campaign_id: int = raw_data.campaign_id
    status_id: int = raw_data.status_id
    first_name: str = raw_data.first_name
    last_name: str = raw_data.last_name
    company: str = raw_data.company
    email: str = raw_data.email
    phone: str = raw_data.phone
    source_detail: str = raw_data.source_detail
    priority: int = raw_data.priority
    is_converted: int = raw_data.is_converted
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at

    query = db.query(models.Leads)
    query = query.filter(and_(models.Leads.id == id))
    leads_edited_record = query.first()

    if leads_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "phone": phone,
            "company": company,
            "priority": priority,
            "last_name": last_name,
            "status_id": status_id,
            "created_at": created_at,
            "first_name": first_name,
            "updated_at": updated_at,
            "campaign_id": campaign_id,
            "is_converted": is_converted,
            "source_detail": source_detail,
            "assigned_user_id": assigned_user_id,
        }.items():
            setattr(leads_edited_record, key, value)

        db.commit()
        db.refresh(leads_edited_record)

        leads_edited_record = (
            leads_edited_record.to_dict()
            if hasattr(leads_edited_record, "to_dict")
            else vars(leads_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"leads_edited_record": leads_edited_record},
    }
    return res


async def put_users_id(db: Session, raw_data: schemas.PutUsersId):
    id: int = raw_data.id
    role_id: int = raw_data.role_id
    first_name: str = raw_data.first_name
    last_name: str = raw_data.last_name
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    phone: str = raw_data.phone
    is_active: int = raw_data.is_active
    last_login_at: str = raw_data.last_login_at
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "phone": phone,
            "role_id": role_id,
            "is_active": is_active,
            "last_name": last_name,
            "created_at": created_at,
            "first_name": first_name,
            "updated_at": updated_at,
            "last_login_at": last_login_at,
            "password_hash": password_hash,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()
        db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def put_lead_statuses_id(db: Session, raw_data: schemas.PutLeadStatusesId):
    id: int = raw_data.id
    status_name: str = raw_data.status_name
    description: str = raw_data.description
    sort_order: int = raw_data.sort_order
    is_final: int = raw_data.is_final
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at

    query = db.query(models.LeadStatuses)
    query = query.filter(and_(models.LeadStatuses.id == id))
    lead_statuses_edited_record = query.first()

    if lead_statuses_edited_record:
        for key, value in {
            "id": id,
            "is_final": is_final,
            "created_at": created_at,
            "sort_order": sort_order,
            "updated_at": updated_at,
            "description": description,
            "status_name": status_name,
        }.items():
            setattr(lead_statuses_edited_record, key, value)

        db.commit()
        db.refresh(lead_statuses_edited_record)

        lead_statuses_edited_record = (
            lead_statuses_edited_record.to_dict()
            if hasattr(lead_statuses_edited_record, "to_dict")
            else vars(lead_statuses_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"lead_statuses_edited_record": lead_statuses_edited_record},
    }
    return res


async def delete_interactions_id(db: Session, id: int):

    query = db.query(models.Interactions)
    query = query.filter(and_(models.Interactions.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        interactions_deleted = record_to_delete.to_dict()
    else:
        interactions_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"interactions_deleted": interactions_deleted},
    }
    return res


async def delete_campaigns_id(db: Session, id: int):

    query = db.query(models.Campaigns)
    query = query.filter(and_(models.Campaigns.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        campaigns_deleted = record_to_delete.to_dict()
    else:
        campaigns_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"campaigns_deleted": campaigns_deleted},
    }
    return res
