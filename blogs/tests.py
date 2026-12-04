from django.test import TestCase
from django.urls import reverse

from .models import Category


class PostsByCategoryTests(TestCase):
    def test_redirects_home_when_category_has_no_published_posts(self):
        category = Category.objects.create(category_name='Empty')

        response = self.client.get(
            reverse('posts_by_category', args=[category.pk])
        )

        self.assertRedirects(response, reverse('home'))

    def test_redirects_home_when_category_does_not_exist(self):
        response = self.client.get(reverse('posts_by_category', args=[999]))

        self.assertRedirects(response, reverse('home'))
