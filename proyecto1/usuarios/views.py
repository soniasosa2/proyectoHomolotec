import random
from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from app1.models import PerfilUsuario


def landing(request):
    if request.method == 'POST':
        nombre = request.POST.get('nombre', '').strip()
        instituto = request.POST.get('instituto', '').strip()
        email = request.POST.get('email', '').strip()

        print("==========================================")
        print("📩 NUEVA CONSULTA DE CONTRATACIÓN HOMOLOTEC:")
        print(f"Contacto: {nombre} ({email}) - Instituto: {instituto}")
        print("==========================================")

        messages.success(request, f'¡Muchas gracias {nombre}! Recibimos tu consulta sobre "{instituto}". Nos comunicaremos a la brevedad.')
        return redirect('landing')

    return render(request, 'app1/landing.html')


def index(request):
    if request.user.is_authenticated and hasattr(request.user, 'perfil'):
        if request.user.perfil.rol == 'ALUMNO':
            return redirect('panel_alumno')
        elif request.user.perfil.rol == 'SECRETARIA':
            return redirect('secretaria_dashboard')
        elif request.user.perfil.rol == 'JEFE_CARRERA':
            return redirect('jefe_inicio')
        elif request.user.perfil.rol == 'PROFESOR':
            return redirect('profesor_inicio')

    if request.method == 'POST':
        correo = request.POST.get('correo', '').strip()
        password = request.POST.get('password')

        user = authenticate(request, username=correo, password=password)

        if user is not None:
            login(request, user)
            if hasattr(user, 'perfil'):
                if user.perfil.rol == 'ALUMNO':
                    return redirect('panel_alumno')
                elif user.perfil.rol == 'SECRETARIA':
                    return redirect('secretaria_dashboard')
                elif user.perfil.rol == 'JEFE_CARRERA':
                    return redirect('jefe_inicio')
                elif user.perfil.rol == 'PROFESOR':
                    return redirect('profesor_inicio')
            return redirect('login')
        else:
            messages.error(request, 'Correo electrónico o contraseña incorrectos.')

    return render(request, 'app1/index.html')


def cerrar_sesion(request):
    try:
        logout(request)
        return redirect('landing')
    except Exception:
        return redirect('login')


def activar_cuenta(request):
    if request.method == 'POST':
        dni = request.POST.get('dni', '').strip()
        fecha_nacimiento = request.POST.get('fecha_nacimiento')
        correo = request.POST.get('correo', '').strip()
        password = request.POST.get('password')
        password_confirm = request.POST.get('password_confirm')

        if password != password_confirm:
            messages.error(request, 'Las contraseñas no coinciden.')
            return render(request, 'app1/activar_cuenta.html')

        if len(password) < 8:
            messages.error(request, 'La contraseña debe tener al menos 8 caracteres.')
            return render(request, 'app1/activar_cuenta.html')

        if User.objects.filter(email=correo).exists():
            messages.error(request, 'El correo electrónico ya se encuentra registrado con otra cuenta.')
            return render(request, 'app1/activar_cuenta.html')

        try:
            perfil = PerfilUsuario.objects.get(dni=dni)
        except PerfilUsuario.DoesNotExist:
            messages.error(request, 'No fue posible verificar tu identidad con el DNI ingresado. Comunicate con Secretaría.')
            return render(request, 'app1/activar_cuenta.html')

        if perfil.fecha_nacimiento and fecha_nacimiento:
            if str(perfil.fecha_nacimiento) != str(fecha_nacimiento):
                messages.error(request, 'Los datos personales ingresados no coinciden con la información registrada. Verificá los datos o comunicate con Secretaría.')
                return render(request, 'app1/activar_cuenta.html')

        if perfil.cuenta_activada:
            messages.error(request, 'Esta cuenta ya se encuentra activada. Podés iniciar sesión directamente.')
            return render(request, 'app1/activar_cuenta.html')

        codigo = str(random.randint(100000, 999999))
        perfil.codigo_verificacion = codigo
        perfil.save()

        request.session['activacion_perfil_id'] = perfil.id
        request.session['activacion_correo'] = correo
        request.session['activacion_password'] = password

        print("==========================================")
        print(f"📧 CÓDIGO DE VERIFICACIÓN ENVIADO: {codigo}")
        print("==========================================")

        return redirect('verificar_codigo')

    return render(request, 'app1/activar_cuenta.html')


def verificar_codigo(request):
    perfil_id = request.session.get('activacion_perfil_id')
    correo = request.session.get('activacion_correo', 'tu-correo@email.com')
    password = request.session.get('activacion_password')

    if not perfil_id:
        return redirect('activar_cuenta')

    perfil = PerfilUsuario.objects.get(id=perfil_id)

    if request.method == 'POST':
        codigo_ingresado = "".join([
            request.POST.get('d1', ''),
            request.POST.get('d2', ''),
            request.POST.get('d3', ''),
            request.POST.get('d4', ''),
            request.POST.get('d5', ''),
            request.POST.get('d6', ''),
        ]).strip()

        if codigo_ingresado == perfil.codigo_verificacion:
            user = User.objects.create_user(
                username=correo,
                email=correo,
                password=password,
                first_name=perfil.nombre_apellido
            )
            perfil.user = user
            perfil.cuenta_activada = True
            perfil.codigo_verificacion = None
            perfil.save()

            request.session.flush()
            return redirect('registro_exitoso')
        else:
            messages.error(request, 'El código ingresado es incorrecto. Verificalo en la terminal.')

    return render(request, 'app1/verificar_codigo.html', {'correo': correo})


def registro_exitoso(request):
    return render(request, 'app1/registro_exitoso.html')