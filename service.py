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


async def get_external_gnews_apis(db: Session):

    import requests

    headers = {}
    params = {"token": "750140cdc763cfaf6f9d306f27b0a6cc"}
    json_data = None
    apiResponse = requests.get(
        "https://gnews.io/api/v4/top-headlines?token=750140cdc763cfaf6f9d306f27b0a6cc",
        headers=headers,
        params=params,
        json=json_data,
    )
    apis = apiResponse.json()

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"apis": apis},
    }
    return res
