from django.contrib.auth.models import User
from rest_framework.test import APITestCase

from .models import Evento


class EventoMiosFilterTests(APITestCase):
    def setUp(self):
        self.organizador = User.objects.create_user(username='organizador', password='password')
        self.otro_usuario = User.objects.create_user(username='otro', password='password')
        self.evento_propio = Evento.objects.create(
            titulo='Evento propio',
            descripcion='Descripción del evento propio',
            lugar='Auditorio',
            organizador=self.organizador.username,
        )
        self.evento_ajeno = Evento.objects.create(
            titulo='Evento ajeno',
            descripcion='Descripción del evento ajeno',
            lugar='Biblioteca',
            organizador=self.otro_usuario.username,
        )

    def test_mios_1_returns_only_authenticated_users_events(self):
        self.client.force_authenticate(user=self.organizador)

        response = self.client.get('/api/v1/eventos/', {'mios': '1'})

        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            [evento['id'] for evento in response.data['results']],
            [self.evento_propio.id],
        )

    def test_mios_1_is_ignored_for_anonymous_users(self):
        response = self.client.get('/api/v1/eventos/', {'mios': '1'})

        self.assertEqual(response.status_code, 200)
        self.assertCountEqual(
            [evento['id'] for evento in response.data['results']],
            [self.evento_propio.id, self.evento_ajeno.id],
        )
