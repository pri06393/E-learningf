from sqlalchemy.orm import Session
from Learning.Services import Model, Schema,  Database
from fastapi import Depends

def CreateModules(module: Schema.Modules, db: Session= Depends(Database.get_db)):
    new_module = Model.Modules(
        User_id = module.User_id,
        Course_id = module.Course_id,
        Module_name = module.Module_name,
        Learning_content = module.learning_content
        
    )
    db.add(new_module)
    db.commit()
    db.refresh(new_module)
    return new_module

def ListModules(db: Session):
    return db.query(Model.Modules).all()

def GetModules(Module_id: int, db: Session):
    return db.query(Model.Modules).filter(Model.Modules.Module_id == Module_id).first()