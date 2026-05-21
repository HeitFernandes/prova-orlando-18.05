from django.test import TestCase
from django.urls import reverse
from django.contrib.auth.models import User

from core.forms import LinkForm
from core.models import LinkModel


class LinkFormTest(TestCase):
    def test_form_has_fields(self):
        form = LinkForm()
        expected = ['titulo', 'link', 'observacao']

        self.assertSequenceEqual(expected, list(form.fields))

    def test_form_valid(self):
        form = LinkForm(data={
            'titulo': 'Django',
            'link': 'https://www.djangoproject.com/',
            'observacao': 'Documentação oficial'
        })

        self.assertTrue(form.is_valid())

    def test_form_invalid_without_link(self):
        form = LinkForm(data={
            'titulo': 'Django',
            'link': '',
            'observacao': 'Documentação oficial'
        })

        self.assertFalse(form.is_valid())
        self.assertIn('link', form.errors)


class LinkCrudViewTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='aluno',
            email='aluno@cps.sp.gov.br',
            password='fatec123'
        )

        self.link = LinkModel.objects.create(
            titulo='OpenAI',
            link='https://openai.com/',
            observacao='Site oficial'
        )

    def test_home_requires_login(self):
        response = self.client.get(reverse('home'))

        self.assertEqual(response.status_code, 302)
        self.assertIn('/login/', response.url)

    def test_link_create_requires_login(self):
        response = self.client.get(reverse('link_create'))

        self.assertEqual(response.status_code, 302)
        self.assertIn('/login/', response.url)

    def test_link_update_requires_login(self):
        response = self.client.get(reverse('link_update', args=[self.link.pk]))

        self.assertEqual(response.status_code, 302)
        self.assertIn('/login/', response.url)

    def test_link_delete_requires_login(self):
        response = self.client.get(reverse('link_delete', args=[self.link.pk]))

        self.assertEqual(response.status_code, 302)
        self.assertIn('/login/', response.url)

    def test_home_lists_links(self):
        self.client.login(username='aluno', password='fatec123')

        response = self.client.get(reverse('home'))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'OpenAI')
        self.assertContains(response, 'https://openai.com/')

    def test_create_link(self):
        self.client.login(username='aluno', password='fatec123')

        response = self.client.post(reverse('link_create'), {
            'titulo': 'Python',
            'link': 'https://www.python.org/',
            'observacao': 'Site oficial do Python'
        })

        self.assertRedirects(response, reverse('home'))
        self.assertTrue(LinkModel.objects.filter(titulo='Python').exists())

    def test_update_link(self):
        self.client.login(username='aluno', password='fatec123')

        response = self.client.post(reverse('link_update', args=[self.link.pk]), {
            'titulo': 'OpenAI Atualizado',
            'link': 'https://openai.com/',
            'observacao': 'Observação atualizada'
        })

        self.assertRedirects(response, reverse('home'))

        self.link.refresh_from_db()
        self.assertEqual(self.link.titulo, 'OpenAI Atualizado')
        self.assertEqual(self.link.observacao, 'Observação atualizada')

    def test_delete_link(self):
        self.client.login(username='aluno', password='fatec123')

        response = self.client.post(reverse('link_delete', args=[self.link.pk]))

        self.assertRedirects(response, reverse('home'))
        self.assertFalse(LinkModel.objects.filter(pk=self.link.pk).exists())