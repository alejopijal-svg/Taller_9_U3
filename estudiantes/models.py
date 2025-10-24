from django.db import models

# Modelo para los módulos de aprendizaje (ej. Uso seguro de internet)
class Modulo(models.Model):
    nombre = models.CharField(max_length=100)
    descripcion = models.TextField()

    def __str__(self):
        return self.nombre

# Modelo para el diagnóstico. Un Cuestionario está asociado a un Módulo.
class Cuestionario(models.Model):
    modulo = models.ForeignKey(Modulo, on_delete=models.CASCADE)
    titulo = models.CharField(max_length=100)

    def __str__(self):
        return self.titulo

# Modelo para las preguntas del cuestionario
class Pregunta(models.Model):
    cuestionario = models.ForeignKey(Cuestionario, on_delete=models.CASCADE)
    texto_pregunta = models.CharField(max_length=255)

    def __str__(self):
        return self.texto_pregunta

# Modelo para las respuestas de cada pregunta
class Respuesta(models.Model):
    pregunta = models.ForeignKey(Pregunta, on_delete=models.CASCADE)
    texto_respuesta = models.CharField(max_length=255)
    es_correcta = models.BooleanField(default=False)

    def __str__(self):
        return self.texto_respuesta

# Este modelo registrará el progreso del usuario
class ProgresoUsuario(models.Model):
    usuario = models.ForeignKey('auth.User', on_delete=models.CASCADE)
    modulo = models.ForeignKey(Modulo, on_delete=models.CASCADE)
    porcentaje_progreso = models.IntegerField(default=0)
    completado = models.BooleanField(default=False)