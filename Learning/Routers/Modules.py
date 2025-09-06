from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from Learning.Services import Schema, Database, Auth, Model
from Learning.Repository import Modules as modules_repo
from Learning.Services.Auth import oauth2_scheme

router = APIRouter(prefix="/Modules", tags=["Modules"])

@router.post("/", response_model=Schema.ModulesRead)
def create_modules(module: Schema.Modules, db: Session = Depends(Database.get_db)):
    return modules_repo.CreateModules(module, db)

@router.get("/", response_model=list[Schema.ModulesRead])
def list_modules(db: Session = Depends(Database.get_db)):
    return modules_repo.ListModules(db)

@router.get("/{Module_id}", response_model=Schema.ModulesRead)
def get_module(Module_id: int, db: Session = Depends(Database.get_db)):
    return modules_repo.GetModules(Module_id, db)
