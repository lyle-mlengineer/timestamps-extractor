from fastapi import status
from fastapi import APIRouter, Depends, Request
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates

import logging

from app.core.config import config

templates = Jinja2Templates(directory=config.TEMPLATES_DIR)

router = APIRouter(
    tags=["User Interface"],)


@router.get('/', status_code=status.HTTP_200_OK, response_class=HTMLResponse)
async def get_landing_page(request: Request):
    """Load the home page"""
    logging.info("Loading landing page")
    return templates.TemplateResponse(
        "landing_page.html", 
        {
            "request": request,
        }
    )

@router.get('/register', status_code=status.HTTP_200_OK, response_class=HTMLResponse)
async def get_register_page(request: Request):
    """Load the register page"""
    logging.info("Loading register page")
    return templates.TemplateResponse(
        "register.html", 
        {
            "request": request,
        }
    )

@router.get('/login', status_code=status.HTTP_200_OK, response_class=HTMLResponse)
async def get_login_page(request: Request):
    """Load the login page"""
    logging.info("Loading login page")
    return templates.TemplateResponse(
        "login.html", 
        {
            "request": request,
            "title": "Login"
        } 
    )

@router.get('/user_dashboard', status_code=status.HTTP_200_OK, response_class=HTMLResponse)
async def get_user_dashboard(request: Request):
    """Load the user dashboard"""
    logging.info("Loading user dashboard")
    return templates.TemplateResponse(
        "user_dashboard.html", 
        {
            "request": request,
            "title": "User Dashboard"
        } 
    )

@router.get('/extract_timestamps', status_code=status.HTTP_200_OK, response_class=HTMLResponse)
async def get_extract_timestamps(request: Request):
    """Load the extract timestamps page"""
    logging.info("Loading extract timestamps page")
    return templates.TemplateResponse(
        "extract_timestamps.html", 
        {
            "request": request,
            "title": "Extract Timestamps"
        } 
    )

@router.get('/view', status_code=status.HTTP_200_OK, response_class=HTMLResponse)
async def get_view(request: Request):
    """Load the view page"""
    logging.info("Loading view page")
    return templates.TemplateResponse(
        "view.html", 
        {
            "request": request,
            "title": "View Timestamps"
        } 
    )