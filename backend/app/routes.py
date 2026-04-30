from fastapi import APIRouter, UploadFile
router=APIRouter()
users={'admin':'123456'}

@router.post('/login')
def login(data:dict):
    return {'token':'demo-jwt-token','user':data.get('username','admin')}

@router.post('/kb/upload')
async def upload(file:UploadFile):
    return {'filename':file.filename,'status':'indexed'}

@router.post('/agent/run')
def run(data:dict):
    task=data.get('task','')
    return {'task':task,'flow':['collect','analyze','draft','review'],'status':'done'}

@router.get('/dashboard')
def dashboard():
    return {'users':128,'docs':52034,'accuracy':'85%','saved_hours':300}

@router.get('/report/ppt')
def ppt():
    return {'url':'/downloads/demo-report.pptx'}
