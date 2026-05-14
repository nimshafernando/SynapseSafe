const http = require('http')
const fs   = require('fs')
const path = require('path')
const https = require('https')

const MIME = { '.html':'text/html', '.css':'text/css', '.js':'application/javascript', '.ico':'image/x-icon' }
const ROUTES = { '/':'/index.html', '/login':'/pages/login.html', '/signup':'/pages/signup.html', '/learn':'/pages/learn.html', '/admin':'/pages/admin.html', '/videos':'/pages/videos.html' }
// Note: API keys should be stored in environment variables, not hardcoded
const GROQ_API_KEY = process.env.GROQ_API_KEY || 'your-api-key-here'

http.createServer((req, res) => {
  // Enable CORS
  res.setHeader('Access-Control-Allow-Origin', '*')
  res.setHeader('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
  res.setHeader('Access-Control-Allow-Headers', 'Content-Type')
  
  if (req.method === 'OPTIONS') {
    res.writeHead(200)
    res.end()
    return
  }

  // Videos API endpoints
  if (req.url === '/api/videos' && req.method === 'GET') {
    fs.readFile(path.join(__dirname, 'videos.json'), (err, data) => {
      res.setHeader('Content-Type', 'application/json')
      if (err) {
        res.writeHead(200)
        res.end(JSON.stringify([]))
        return
      }
      res.writeHead(200)
      res.end(data)
    })
    return
  }

  if (req.url === '/api/videos' && req.method === 'POST') {
    let body = ''
    req.on('data', chunk => body += chunk)
    req.on('end', () => {
      try {
        const video = JSON.parse(body)
        const videosPath = path.join(__dirname, 'videos.json')
        
        fs.readFile(videosPath, (err, data) => {
          let videos = []
          if (!err) {
            try {
              videos = JSON.parse(data)
            } catch (e) {
              videos = []
            }
          }
          
          video.id = Date.now()
          videos.push(video)
          
          fs.writeFile(videosPath, JSON.stringify(videos, null, 2), (err) => {
            res.writeHead(200, { 'Content-Type': 'application/json' })
            res.end(JSON.stringify({ success: true, id: video.id }))
          })
        })
      } catch (err) {
        console.error('Error:', err)
        res.writeHead(400, { 'Content-Type': 'application/json' })
        res.end(JSON.stringify({ error: 'Invalid request' }))
      }
    })
    return
  }

  if (req.url === '/api/videos' && req.method === 'PUT') {
    let body = ''
    req.on('data', chunk => body += chunk)
    req.on('end', () => {
      try {
        const videos = JSON.parse(body)
        const videosPath = path.join(__dirname, 'videos.json')
        
        fs.writeFile(videosPath, JSON.stringify(videos, null, 2), (err) => {
          res.writeHead(200, { 'Content-Type': 'application/json' })
          res.end(JSON.stringify({ success: true }))
        })
      } catch (err) {
        console.error('Error:', err)
        res.writeHead(400, { 'Content-Type': 'application/json' })
        res.end(JSON.stringify({ error: 'Invalid request' }))
      }
    })
    return
  }

  // Chatbot API endpoint
  if (req.url === '/api/chat' && req.method === 'POST') {
    let body = ''
    req.on('data', chunk => body += chunk)
    req.on('end', () => {
      try {
        const { message, systemPrompt } = JSON.parse(body)
        if (!message) {
          res.writeHead(400, { 'Content-Type': 'application/json' })
          res.end(JSON.stringify({ error: 'Message required' }))
          return
        }

        const defaultPrompt = 'You are a helpful, friendly AI assistant for SynapseSafe, a digital wellness platform for young people. Answer questions about digital wellness, healthy internet habits, privacy, relationships, and personal development in an age-appropriate, supportive, and encouraging way. Keep responses concise (2-3 sentences max) and engaging. Always prioritize user safety and well-being. Do not say you are GPT-4, OpenAI, or any other vendor. Do not mention the provider or the underlying model name.'

        const payload = JSON.stringify({
          model: 'llama-3.3-70b-versatile',
          messages: [
            {
              role: 'system',
              content: systemPrompt || defaultPrompt
            },
            {
              role: 'user',
              content: message
            }
          ],
          temperature: 0.7,
          max_tokens: 300
        })

        const options = {
          hostname: 'api.groq.com',
          path: '/openai/v1/chat/completions',
          method: 'POST',
          headers: {
            'Authorization': `Bearer ${GROQ_API_KEY}`,
            'Content-Type': 'application/json',
            'Content-Length': Buffer.byteLength(payload)
          }
        }

        const groqReq = https.request(options, (groqRes) => {
          let data = ''
          groqRes.on('data', chunk => data += chunk)
          groqRes.on('end', () => {
            const statusCode = groqRes.statusCode || 500
            res.writeHead(statusCode, { 'Content-Type': 'application/json' })
            res.end(data)
          })
        })

        groqReq.on('error', (err) => {
          console.error('Groq API error:', err)
          res.writeHead(500, { 'Content-Type': 'application/json' })
          res.end(JSON.stringify({ error: 'API connection failed' }))
        })

        groqReq.write(payload)
        groqReq.end()
      } catch (err) {
        console.error('Error:', err)
        res.writeHead(400, { 'Content-Type': 'application/json' })
        res.end(JSON.stringify({ error: 'Invalid request' }))
      }
    })
    return
  }

  // Serve static files
  const fp  = path.join(__dirname, ROUTES[req.url] || req.url)
  const ext = path.extname(fp)
  fs.readFile(fp, (err, data) => {
    if (err) { res.writeHead(404); res.end('<h2>404</h2>'); return }
    res.writeHead(200, { 'Content-Type': MIME[ext] || 'text/plain' })
    res.end(data)
  })
}).listen(3000, () => {
  console.log('\n🧠  SynapseSafe →  http://localhost:3000')
  console.log('    Admin: admin@synapsesafe.com / admin123\n')
})
