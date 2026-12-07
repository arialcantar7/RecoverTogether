from django.test import TestCase
from django.contrib.auth.models import User
from django.urls import reverse

from .models import Post, Comment, JournalEntry


class ContentCRUDTests(TestCase):

    def setUp(self):

        self.owner = User.objects.create_user(
            username='owner',
            password='test-password'
        )

        self.other = User.objects.create_user(
            username='other',
            password='test-password'
        )

        self.post = Post.objects.create(
            user=self.owner,
            content='Original'
        )

        self.comment = Comment.objects.create(
            user=self.owner,
            post=self.post,
            content='Original'
        )

        self.entry = JournalEntry.objects.create(
            user=self.owner,
            title='Original',
            content='Original'
        )

    def cases(self):

        return [
            (
                'post',
                self.post,
                {
                    'category': 'general',
                    'content': 'Updated'
                }
            ),
            (
                'comment',
                self.comment,
                {
                    'content': 'Updated'
                }
            ),
            (
                'journal_entry',
                self.entry,
                {
                    'title': 'Updated',
                    'content': 'Updated'
                }
            )
        ]

    # TEST 1: Owners can edit their content

    def test_owner_can_edit(self):

        self.client.force_login(self.owner)

        for name, obj, data in self.cases():

            with self.subTest(name=name):

                url = reverse(
                    'edit_' + name,
                    args=[obj.pk]
                )

                response = self.client.get(url)

                self.assertEqual(
                    response.status_code,
                    200
                )

                response = self.client.post(
                    url,
                    data
                )

                self.assertEqual(
                    response.status_code,
                    302
                )

                obj.refresh_from_db()

                self.assertEqual(
                    obj.content,
                    'Updated'
                )

                self.assertEqual(
                    obj.user,
                    self.owner
                )

    # TEST 2: Other users cannot edit or delete

    def test_other_user_cannot_edit_or_delete(self):

        self.client.force_login(self.other)

        for name, obj, data in self.cases():

            with self.subTest(name=name):

                edit_url = reverse(
                    'edit_' + name,
                    args=[obj.pk]
                )

                delete_url = reverse(
                    'delete_' + name,
                    args=[obj.pk]
                )

                response = self.client.post(
                    edit_url,
                    data
                )

                self.assertEqual(
                    response.status_code,
                    404
                )

                response = self.client.post(
                    delete_url
                )

                self.assertEqual(
                    response.status_code,
                    404
                )

                obj.refresh_from_db()

                self.assertEqual(
                    obj.content,
                    'Original'
                )

    # TEST 3: Deletion requires POST

    def test_delete_requires_post(self):

        self.client.force_login(self.owner)

        for name, obj, _ in self.cases():

            url = reverse(
                'delete_' + name,
                args=[obj.pk]
            )

            response = self.client.get(url)

            self.assertEqual(
                response.status_code,
                405
            )

    # TEST 4: Owners can delete their content

    def test_owner_can_delete(self):

        self.client.force_login(self.owner)

        for name, obj, _ in reversed(self.cases()):

            url = reverse(
                'delete_' + name,
                args=[obj.pk]
            )

            response = self.client.post(url)

            self.assertEqual(
                response.status_code,
                302
            )

            self.assertFalse(
                type(obj).objects.filter(
                    pk=obj.pk
                ).exists()
            )

    # TEST 5: Journal entries are private

    def test_journal_is_private(self):

        self.client.force_login(self.other)

        response = self.client.get(
            reverse('journal')
        )

        self.assertEqual(
            response.status_code,
            200
        )

        self.assertNotIn(
            self.entry,
            response.context['entries']
        )

    # TEST 6: Guests cannot modify content

    def test_guest_cannot_modify(self):

        for name, obj, data in self.cases():

            edit_url = reverse(
                'edit_' + name,
                args=[obj.pk]
            )

            delete_url = reverse(
                'delete_' + name,
                args=[obj.pk]
            )

            response = self.client.post(
                edit_url,
                data
            )

            self.assertEqual(
                response.status_code,
                302
            )

            response = self.client.post(
                delete_url
            )

            self.assertEqual(
                response.status_code,
                302
            )

            obj.refresh_from_db()

            self.assertEqual(
                obj.content,
                'Original'
            )