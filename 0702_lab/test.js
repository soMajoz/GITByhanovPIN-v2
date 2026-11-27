const assert = require('node:assert/strict');
const http = require('node:http');
const app = require('./index');

function request(port, path) {
  return new Promise((resolve, reject) => {
    const req = http.get({ hostname: '127.0.0.1', port, path }, res => {
      let body = '';
      res.on('data', chunk => { body += chunk; });
      res.on('end', () => {
        try { resolve({ status: res.statusCode, body: JSON.parse(body) }); }
        catch (err) { reject(err); }
      });
    });
    req.setTimeout(5000, () => req.destroy(new Error('HTTP timeout')));
    req.on('error', reject);
  });
}

const server = app.listen(0, '127.0.0.1', async () => {
  try {
    const port = server.address().port;
    const health = await request(port, '/health');
    assert.equal(health.status, 200);
    assert.deepEqual(health.body, { status: 'healthy' });
    const root = await request(port, '/');
    assert.equal(root.status, 200);
    assert.equal(root.body.environment, process.env.ENVIRONMENT || 'development');
    const version = await request(port, '/version');
    assert.equal(version.status, 200);
    assert.equal(version.body.version, process.env.APP_VERSION || '1.0.0');
    console.log('3 HTTP checks passed: /, /health, /version');
  } catch (err) {
    console.error(err);
    process.exitCode = 1;
  } finally {
    server.close();
  }
});
