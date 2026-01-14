
document.addEventListener('DOMContentLoaded', () => {
	const form = document.getElementById('videoForm');
	const urlInput = document.getElementById('videoUrl');
	const processBtn = document.getElementById('processBtn');
	const summaryEl = document.getElementById('summary');
	const keyPointsEl = document.getElementById('keyPoints');
	const quizEl = document.getElementById('quiz');

	form.addEventListener('submit', async (e) => {
		e.preventDefault();
		const url = urlInput.value.trim();
		if (!url) return;

		processBtn.disabled = true;
		processBtn.textContent = 'Processing...';
		summaryEl.textContent = '';
		keyPointsEl.innerHTML = '';
		quizEl.innerHTML = '';

		try {
			const res = await fetch('/api/process', {
				method: 'POST',
				headers: { 'Content-Type': 'application/json' },
				body: JSON.stringify({ url })
			});

			if (!res.ok) {
				const err = await res.text();
				summaryEl.textContent = `Error: ${res.status} ${err}`;
				return;
			}

			const data = await res.json();
			// Render summary
			summaryEl.textContent = data.summary || 'No summary returned.';

			// Render key points
			if (Array.isArray(data.key_points)) {
				data.key_points.forEach(p => {
					const li = document.createElement('li');
					li.textContent = p;
					keyPointsEl.appendChild(li);
				});
			}

			// Render quiz
			if (Array.isArray(data.quiz)) {
				data.quiz.forEach((q, idx) => {
					const qDiv = document.createElement('div');
					qDiv.className = 'question';
					const qTitle = document.createElement('h3');
					qTitle.textContent = `${idx+1}. ${q.question}`;
					qDiv.appendChild(qTitle);

					if (Array.isArray(q.choices) && q.choices.length) {
						const ul = document.createElement('ul');
						q.choices.forEach(choice => {
							const li = document.createElement('li');
							li.textContent = choice;
							ul.appendChild(li);
						});
						qDiv.appendChild(ul);
					}

					quizEl.appendChild(qDiv);
				});
			}

			} catch (err) {
				// If backend not available, fallback to client-side stub so UI can be tested offline.
				console.warn('Fetch failed, using client-side stub:', err);
				const data = {
					transcript: 'Stub transcript (client-side).',
					summary: 'Stub summary: fallback used because backend was not available.',
					key_points: ['Point A (stub)', 'Point B (stub)', 'Point C (stub)'],
					quiz: Array.from({length:10}).map((_,i)=>({
						question: `Stub question ${i+1}`,
						choices: ['Option A','Option B','Option C','Option D'],
						answer: 'Option A'
					}))
				};

				// render stubbed data
				summaryEl.textContent = data.summary || 'No summary returned.';
				if (Array.isArray(data.key_points)) {
					data.key_points.forEach(p => {
						const li = document.createElement('li');
						li.textContent = p;
						keyPointsEl.appendChild(li);
					});
				}
				if (Array.isArray(data.quiz)) {
					data.quiz.forEach((q, idx) => {
						const qDiv = document.createElement('div');
						qDiv.className = 'question';
						const qTitle = document.createElement('h3');
						qTitle.textContent = `${idx+1}. ${q.question}`;
						qDiv.appendChild(qTitle);

						if (Array.isArray(q.choices) && q.choices.length) {
							const ul = document.createElement('ul');
							q.choices.forEach(choice => {
								const li = document.createElement('li');
								li.textContent = choice;
								ul.appendChild(li);
							});
							qDiv.appendChild(ul);
						}

						quizEl.appendChild(qDiv);
					});
				}
			} finally {
			processBtn.disabled = false;
			processBtn.textContent = 'Process Video';
		}
	});
});
