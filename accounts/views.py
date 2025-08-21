import json, datetime, jwt
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.conf import settings
from django.contrib.auth.hashers import make_password, check_password
from .models import User

def _generate_jwt(user_id):
    payload = {
        'user_id': user_id,
        'exp': datetime.datetime.utcnow() + datetime.timedelta(seconds=settings.JWT_EXP_SECONDS),
        'iat': datetime.datetime.utcnow(),
    }
    token = jwt.encode(payload, settings.JWT_SECRET, algorithm=settings.JWT_ALGORITHM)
    if isinstance(token, bytes):
        token = token.decode('utf-8')
    return token

def _decode_jwt(token):
    try:
        payload = jwt.decode(token, settings.JWT_SECRET, algorithms=[settings.JWT_ALGORITHM])
        return payload.get('user_id')
    except jwt.ExpiredSignatureError:
        return None
    except jwt.InvalidTokenError:
        return None

@csrf_exempt
def register(request):
    if request.method != 'POST':
        return JsonResponse({'error': 'POST required'}, status=400)
    try:
        data = json.loads(request.body.decode('utf-8'))
        username = data.get('username')
        email = data.get('email')
        password = data.get('password')
        if not username or not email or not password:
            return JsonResponse({'error': 'username, email and password required'}, status=400)
        if User.objects.filter(username=username).exists():
            return JsonResponse({'error': 'username already exists'}, status=400)
        if User.objects.filter(email=email).exists():
            return JsonResponse({'error': 'email already exists'}, status=400)
        user = User(username=username, email=email, password=make_password(password))
        user.save()
        return JsonResponse({'message': 'user created'})
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)

@csrf_exempt
def login_view(request):
    if request.method != 'POST':
        return JsonResponse({'error': 'POST required'}, status=400)
    try:
        data = json.loads(request.body.decode('utf-8'))
        username = data.get('username')
        password = data.get('password')
        if not username or not password:
            return JsonResponse({'error': 'username and password required'}, status=400)
        try:
            user = User.objects.get(username=username)
        except User.DoesNotExist:
            return JsonResponse({'error': 'user not found'}, status=404)
        if check_password(password, user.password):
            token = _generate_jwt(user.id)
            return JsonResponse({'token': token})
        else:
            return JsonResponse({'error': 'invalid credentials'}, status=401)
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)

def home(request):
    return JsonResponse({'message': 'This is a public endpoint. Use /accounts/protected/ for JWT protected.'})

def protected_example(request):
    auth = request.headers.get('Authorization', '')
    if not auth.startswith('Bearer '):
        return JsonResponse({'error': 'Authorization header missing or invalid'}, status=401)
    token = auth.split(' ', 1)[1]
    user_id = _decode_jwt(token)
    if not user_id:
        return JsonResponse({'error': 'invalid or expired token'}, status=401)
    try:
        user = User.objects.get(id=user_id)
        return JsonResponse({'message': f'Hello {user.username}', 'email': user.email})
    except User.DoesNotExist:
        return JsonResponse({'error': 'user not found'}, status=404)
