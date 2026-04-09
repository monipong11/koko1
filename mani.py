from flask import Flask, render_template_string, request, jsonify

app = Flask(__name__)

# HTML Template (simple frontend)
HTML = '''
<!DOCTYPE html>
<html lang="en">
<head>
	<meta charset="UTF-8">
	<title>Math Solver</title>
	<style>
		body { font-family: Arial; background: #f7f7f7; padding: 40px; }
		.container { background: #fff; padding: 30px; border-radius: 8px; max-width: 400px; margin: auto; box-shadow: 0 2px 8px #ccc; }
		input, button { padding: 10px; margin: 8px 0; width: 100%; }
		.result { margin-top: 20px; font-size: 1.2em; color: #2a7; }
	</style>
</head>
<body>
	<div class="container">
		<h2>Math Solver</h2>
		<form id="math-form">
			<input type="text" id="expression" placeholder="Enter math expression (e.g. 2+2*3)" required />
			<button type="submit">Solve</button>
		</form>
		<div class="result" id="result"></div>
	</div>
	<script>
		document.getElementById('math-form').onsubmit = async function(e) {
			e.preventDefault();
			const expr = document.getElementById('expression').value;
			const resDiv = document.getElementById('result');
			resDiv.textContent = 'Calculating...';
			const resp = await fetch('/solve', {
				method: 'POST',
				headers: { 'Content-Type': 'application/json' },
				body: JSON.stringify({ expression: expr })
			});
			const data = await resp.json();
			if (data.error) resDiv.textContent = 'Error: ' + data.error;
			else resDiv.textContent = 'Result: ' + data.result;
		};
	</script>
</body>
</html>
'''

@app.route('/')
def index():
	return render_template_string(HTML)

@app.route('/solve', methods=['POST'])
def solve():
	data = request.get_json()
	expr = data.get('expression', '')
	try:
		# WARNING: eval is dangerous! For demo only. Use math parser in production.
		result = eval(expr, {"__builtins__": None}, {})
		return jsonify({'result': result})
	except Exception as e:
		return jsonify({'error': str(e)})

if __name__ == '__main__':
	app.run(debug=True)
