async function run() {
  const q = document.getElementById('query').value;
  const uid = document.getElementById('user_id').value || 'guest';

  if (!q) {
    alert('Enter a query');
    return;
  }

  document.getElementById('result').innerText = 'Loading...';

  try {
    const res = await fetch(`http://127.0.0.1:8000/api/query?query=${encodeURIComponent(q)}&user_id=${encodeURIComponent(uid)}`);

    if (!res.ok) {
      throw new Error('Server error ' + res.status);
    }

    const j = await res.json();

    // FIX: use correct field "compacted"
    document.getElementById('result').innerText = j.compacted || JSON.stringify(j, null, 2);

    // WARNINGS
    if (j.warnings && j.warnings.length) {
      document.getElementById('warnings').innerText = 'Warnings: ' + j.warnings.join(', ');
    } else {
      document.getElementById('warnings').innerText = '';
    }

  } catch (e) {
    document.getElementById('result').innerText = 'Error: ' + e.message;
  }
}
