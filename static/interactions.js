document.querySelectorAll('.like-button').forEach(button => {

    const form = button.closest('form');

    form.addEventListener('submit', async event => {

        event.preventDefault();
        button.disabled = true;

        try {
            const response = await fetch(form.action, {
                method: 'POST',
                body: new FormData(form),
                headers: {
                    'X-Requested-With': 'XMLHttpRequest'
                }
            });

            if (!response.ok || response.redirected) {
                throw new Error('Like request failed');
            }

            const data = await response.json();

            button.classList.toggle('liked', data.liked);

            button.setAttribute(
                'aria-pressed',
                String(data.liked)
            );

            button.querySelector('.heart').textContent =
                data.liked ? '♥' : '♡';

            button.querySelector('.like-count').textContent =
                data.count;

        } catch (error) {
            console.error(error);
            alert('Could not update your like. Please try again.');

        } finally {
            button.disabled = false;
        }

    });

});