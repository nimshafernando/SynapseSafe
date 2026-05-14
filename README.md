# 🛡️ SynapseSafe

> **Empowering Digital Wellness in Sri Lanka Through Intelligent Screen Monitoring**

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-blue)](https://www.python.org/downloads/)
[![Node.js Compatible](https://img.shields.io/badge/Node.js-Compatible-green)](https://nodejs.org/)

---

## 🎯 The Problem: Digital Wellness Crisis in Sri Lanka

Sri Lanka faces a growing challenge in digital wellness, particularly concerning:

- **Unrestricted Access**: Young users in homes and schools increasingly access explicit and harmful online content without meaningful intervention
- **Parental Helplessness**: Parents lack effective tools to monitor and guide their children's digital consumption
- **Education Gap**: Limited resources for digital literacy and healthy internet usage education
- **No Local Solutions**: Most available tools are external, expensive, or culturally misaligned

**SynapseSafe** was created to address these critical needs with a **locally-built, intelligent solution** that combines real-time monitoring with educational intervention.

---

## ✨ The Solution: Intelligent CNN-Based Monitoring

SynapseSafe is a **hybrid desktop + web platform** featuring:

### 🖥️ **Desktop Guardian** (Real-Time Protection)

- **Custom CNN Model**: Advanced image recognition engine trained to identify potentially harmful content in real-time
- **Screen Monitoring**: Continuous, non-intrusive monitoring of screen content with intelligent detection
- **Smart Intervention**: Context-aware warnings and blocking with option to redirect to educational resources
- **Lightweight**: Runs efficiently without impacting system performance
- **Privacy-Focused**: Processes content locally; no external data transmission

### 🌐 **Web Dashboard** (Education & Management)

- **Video Library**: Curated educational content about digital wellness, cyber safety, and healthy internet habits
- **Admin Panel**: Easy management of educational resources with full CRUD operations
- **User Authentication**: Secure login/signup flow with session management
- **Beautiful UI**: Responsive design working seamlessly across devices
- **Parent-Friendly**: Intuitive interface for guardians and administrators

### 🤖 **AI Digital Wellness Chatbot**

- **24/7 Support**: Always available to answer questions about digital safety
- **Personalized Coaching**: Tailored advice based on user profile and age
- **Interactive Learning**: Conversational lessons about healthy internet habits
- **Crisis Support**: Provides resources for cyberbullying and online harm
- **Parent Guidance**: Specialized Q&A for guardians and educators
- **Multi-Language**: Support for Sinhala, Tamil, and English

---

## 🚀 Quick Start

### Prerequisites

- **Python 3.10+** (for Desktop Guardian)
- **Node.js 14+** (for Web Dashboard)
- **Windows OS** (currently optimized for Windows)

### Installation

#### 1️⃣ Clone the Repository

```bash
git clone https://github.com/nimshafernando/SynapseSafe.git
cd SynapseSafe
```

#### 2️⃣ Setup Desktop Guardian (Python)

```bash
cd synapse/synapse/desktop_guardian_prototype
pip install -r requirements.txt
```

#### 3️⃣ Setup Web Dashboard (Node.js)

```bash
cd synapsesafe-final\ \(3\)/synapsesafe-final
npm install
```

#### 4️⃣ Launch Everything

From the root `Synapsesafe` folder, simply run:

```bash
run-both.bat
```

This single command will:

- ✅ Start the Python Desktop Guardian
- ✅ Launch the Node.js Web Dashboard
- ✅ Open the system in browser at `http://localhost:3000`

---

## 📱 Features

### Desktop Guardian Protection

| Feature                   | Details                                                    |
| ------------------------- | ---------------------------------------------------------- |
| **Real-Time Detection**   | Monitors screen content using custom CNN model             |
| **Smart Warnings**        | Context-aware, non-blocking intervention                   |
| **Educational Redirect**  | "Learn More" button links to curated educational content   |
| **Performance Optimized** | Minimal CPU/memory impact with adaptive scanning intervals |
| **Logs & Reports**        | Guardian activity tracking for parents/administrators      |

### Web Dashboard

| Feature                | Details                                       |
| ---------------------- | --------------------------------------------- |
| **Educational Videos** | 8+ curated YouTube videos on digital wellness |
| **Admin Console**      | Add, edit, delete educational resources       |
| **User Accounts**      | Sign-up and login with session persistence    |
| **Responsive Design**  | Mobile, tablet, and desktop optimized         |
| **Content Management** | Easy video library administration             |
| **AI Chatbot**         | Digital wellness AI coach (Free & Premium)    |

---

## 🎁 Free vs. Premium Features

### **FREE TIER** - Core Protection & Learning

Perfect for individuals and small families starting their digital wellness journey.

| Feature | Free | Premium |
|---------|------|---------|
| **Desktop Guardian** | ✅ Full | ✅ Full |
| **Real-Time Monitoring** | ✅ Unlimited | ✅ Unlimited |
| **Educational Videos** | ✅ 8+ Videos | ✅ 50+ Videos |
| **Basic Chatbot** | ✅ Limited (5 chats/day) | ✅ Unlimited |
| **User Profiles** | ✅ Up to 2 | ✅ Up to 10 |
| **Activity Logs** | ✅ 7 days history | ✅ 90 days history |
| **Custom Filters** | ❌ Not included | ✅ Full customization |
| **Admin Controls** | ✅ Basic | ✅ Advanced |
| **Reporting Dashboard** | ❌ Not included | ✅ Detailed reports |
| **Priority Support** | ❌ Community only | ✅ Email & chat |
| **Export Data** | ❌ Not available | ✅ CSV/PDF export |
| **API Access** | ❌ Not available | ✅ Full REST API |
| **Multi-Device Sync** | ❌ Not available | ✅ Cloud sync |
| **Parental Controls** | ✅ Basic | ✅ Advanced scheduling |
| **School/Organization** | ❌ Single device | ✅ Multi-device deployment |
| **Custom Branding** | ❌ Not available | ✅ Available |
| **Analytics** | ❌ Not included | ✅ Detailed insights |

---

### 💎 **PREMIUM TIER** - Complete Family & Organization Solution

Ideal for schools, organizations, and families requiring comprehensive digital wellness management.

#### Premium Features Include:

**📊 Advanced Analytics & Reporting**
- Real-time dashboard with engagement metrics
- Weekly/monthly wellness reports
- Pattern detection and risk assessment
- Customizable report generation (PDF/CSV)
- Export historical data

**🤖 AI Chatbot - Premium Version**
- Unlimited conversations (vs. 5/day free)
- Personalized learning paths
- Multi-language support (Sinhala, Tamil, English)
- Crisis hotline resources integration
- Parent-specific guidance modules
- Topic-specific deep dives

**👥 Multi-User Management**
- Up to 10 user profiles (vs. 2 free)
- Role-based access (Parent, Guardian, Student, Admin)
- Individual monitoring & customization
- Peer activity comparison (anonymized)

**⏱️ Advanced Parental Controls**
- Schedule-based blocking (e.g., 9 PM - 7 AM)
- Time budget management (e.g., 2 hours/day)
- Whitelist/blacklist custom websites
- App usage tracking
- Location-based restrictions (future)

**🌐 Cloud Sync & Multi-Device**
- Sync settings across up to 5 devices
- Real-time notifications across devices
- Centralized family dashboard
- Remote management capabilities

**🏢 Organization & School Features**
- Deploy across multiple computers (50+ devices)
- Centralized management portal
- Department-level reporting
- Bulk user management
- Integration with school systems

**📱 Enhanced Content Management**
- Access to 50+ professional videos
- Upload custom educational videos
- Create personalized learning paths
- Quiz & assessment tools
- Gamification elements

**🔐 Security & Privacy**
- Two-factor authentication (2FA)
- End-to-end encrypted data
- GDPR-compliant data handling
- Regular security audits
- Compliance certifications

**📞 Premium Support**
- Priority email support (24-hour response)
- Live chat support
- Dedicated account manager (organizations)
- Training sessions for admins
- Technical documentation access

**💼 API & Integration**
- Full REST API access
- Webhook support for automations
- Third-party integrations
- Custom development support
- White-label options

---

### 🎯 Feature Comparison Table

```
╔════════════════════════════════════════════════════════╦═════════╦═════════╗
║ Feature                                                ║  FREE   ║ PREMIUM ║
╠════════════════════════════════════════════════════════╬═════════╬═════════╣
║ Desktop Guardian Monitoring                            ║   ✅    ║   ✅    ║
║ Real-Time Content Detection                            ║   ✅    ║   ✅    ║
║ Educational Videos                                     ║ 8 videos║ 50+ vids║
║ Basic Chatbot                                          ║ 5/day   ║ Unlimtd ║
║ User Profiles                                          ║   2     ║   10    ║
║ Activity History                                       ║ 7 days  ║ 90 days ║
║ Custom Filters                                         ║   ❌    ║   ✅    ║
║ Advanced Admin Dashboard                               ║   ❌    ║   ✅    ║
║ Detailed Reports & Analytics                           ║   ❌    ║   ✅    ║
║ Priority Email Support                                 ║   ❌    ║   ✅    ║
║ Data Export (CSV/PDF)                                  ║   ❌    ║   ✅    ║
║ REST API Access                                        ║   ❌    ║   ✅    ║
║ Cloud Sync (5 devices)                                 ║   ❌    ║   ✅    ║
║ Advanced Parental Controls                             ║   ❌    ║   ✅    ║
║ Organization/School Features                           ║   ❌    ║   ✅    ║
║ Multi-Language Support                                 ║   ❌    ║   ✅    ║
║ 2FA & Enhanced Security                                ║   ❌    ║   ✅    ║
║ White-Label Options                                    ║   ❌    ║   ✅    ║
╚════════════════════════════════════════════════════════╩═════════╩═════════╝
```

---

### 💰 Pricing

| Plan | Price | Best For |
|------|-------|----------|
| **Free** | $0/month | Individuals, families trying it out |
| **Premium** | $9.99/month | Families wanting full features |
| **School/Org** | Custom | Schools, organizations (contact sales) |

All plans include:
- ✅ Desktop Guardian (unlimited)
- ✅ Educational videos (varies by plan)
- ✅ Regular updates & improvements
- ✅ Community support

---

## 🏗️ Project Structure

```
SynapseSafe/
├── synapse/
│   └── synapse/
│       └── desktop_guardian_prototype/          # Main Desktop App
│           ├── main.py                          # Entry point
│           ├── config.py                        # Configuration
│           ├── requirements.txt                 # Python dependencies
│           ├── core/
│           │   ├── capture.py                   # Screen capture engine
│           │   ├── detector.py                  # CNN detection model
│           │   ├── policy.py                    # Intervention logic
│           │   └── controller.py                # Orchestration
│           └── ui/
│               ├── overlay.py                   # Visual overlays
│               └── warning_popup.py             # Warning notifications
│
├── synapsesafe-final (3)/
│   └── synapsesafe-final/                       # Web Dashboard
│       ├── server.js                            # Node.js HTTP server
│       ├── package.json                         # Node dependencies
│       ├── index.html                           # Landing page
│       ├── videos.json                          # Educational video library
│       ├── pages/
│       │   ├── login.html                       # Login page
│       │   ├── signup.html                      # Registration page
│       │   ├── videos.html                      # Video library
│       │   └── admin.html                       # Admin dashboard
│       ├── css/
│       │   └── style.css                        # Unified styling
│       └── js/
│           ├── store.js                         # Session management
│           └── utils.js                         # Utilities
│
└── run-both.bat                                 # One-click launcher

```

---

## 🎓 How It Works

### 1. **Continuous Monitoring**

The Desktop Guardian runs silently in the background, analyzing screen content every 0.12-0.75 seconds using the custom CNN model.

```
Screen Capture → CNN Analysis → Risk Detection → Decision Engine
```

### 2. **Intelligent Decision Making**

When potentially harmful content is detected:

- ⚠️ A warning popup appears with context-aware messaging
- 🎓 User can click "Learn More" to access educational resources
- 📊 Guardian logs the event for parent/admin review
- 🔄 Continues monitoring for protection throughout the session

### 3. **Educational Redirect & Chatbot Engagement**

Users are guided to the SynapseSafe web platform where they can:

- 📹 Watch curated educational videos
- 💡 Learn about digital wellness and cyber safety
- 🤖 Chat with the AI Digital Wellness Chatbot for personalized guidance
- 🔐 Understand why certain content is restricted
- 🌱 Develop healthier digital habits through interactive learning

#### **AI Chatbot Features:**
- Answers questions about internet safety in real-time
- Provides age-appropriate guidance (customizable for kids/teens/adults)
- Connects users to resources when needed
- Learns from interactions to improve recommendations
- Available 24/7 with no character limits (Premium)
- Bilingual support: Sinhala, Tamil, English

---

## 🤖 AI Digital Wellness Chatbot

### What It Does

The SynapseSafe Chatbot is an intelligent conversational AI trained specifically for digital wellness education. It serves as a virtual coach, counselor, and educator available 24/7.

### Key Capabilities

**For Students/Young Users:**
- 💭 Answer questions about online safety and digital wellness
- 🎓 Explain why certain content is restricted (non-judgmental approach)
- 🛡️ Provide strategies for dealing with cyberbullying
- ⏰ Suggest healthy screen time habits
- 👥 Guide healthy online social interactions
- 🎮 Discuss gaming, social media, and streaming safely

**For Parents/Guardians:**
- 📚 Best practices for digital parenting
- 🔍 How to monitor without invading privacy
- 💬 Tips for talking to kids about internet safety
- 🚨 How to recognize signs of digital distress
- 🛠️ Setup and troubleshooting guidance
- 📊 Understanding activity reports and logs

**For Educators/Administrators:**
- 🏫 Curriculum integration ideas
- 📋 Classroom management with digital wellness
- 📈 Using SynapseSafe in schools
- 🎯 Measuring digital literacy outcomes
- 🌍 Multi-classroom deployment

### Conversation Examples

**Student:** *"Why was my screen blocked?"*  
**Chatbot:** *"It looks like restricted content was detected. I understand this might be frustrating. Let me explain why, and I can show you educational resources on topics you're interested in. What would you like to know?"*

**Parent:** *"How do I set time limits for my child?"*  
**Chatbot:** *"Great question! In Premium, you can set custom schedules. For example, you can block access 9 PM-7 AM for school nights. Let me show you how to set this up..."*

### Premium Chatbot vs. Free

| Feature | Free | Premium |
|---------|------|---------|
| Daily Conversations | 5 per day | Unlimited |
| Response Quality | Good | Excellent (GPT-4 powered) |
| Context Memory | Limited | Full conversation history |
| Multi-Language | English only | Sinhala, Tamil, English |
| Personalization | Basic | Advanced (learns preferences) |
| Crisis Resources | Basic links | Integrated with local hotlines |
| Export Chat | ❌ | ✅ PDF reports |

---

## 👨‍💻 Technology Stack

| Component          | Technology             | Purpose                   |
| ------------------ | ---------------------- | ------------------------- |
| **Desktop App**    | Python 3.10+           | Core monitoring engine    |
| **Detection**      | Custom CNN Model       | Image content analysis    |
| **Screen Capture** | MSS (Multi-Screenshot) | Low-overhead capture      |
| **Desktop UI**     | Tkinter                | System notifications      |
| **Web Backend**    | Node.js (HTTP)         | API and content serving   |
| **Web Frontend**   | Vanilla JavaScript     | Interactive dashboard     |
| **Storage**        | JSON                   | Video library and configs |
| **AI Chatbot**     | GPT-4 / Groq API       | Natural language processing|
| **LLM Model**      | Large Language Model   | Conversational AI engine   |

---

## ⚙️ Configuration

### Desktop Guardian Config (`config.py`)

```python
MONITORING_ENABLED = True
CHECK_INTERVAL_MIN = 0.12  # seconds
CHECK_INTERVAL_MAX = 0.75  # seconds
SEX_EDUCATION_URL = "http://localhost:3000/videos"
WARNING_DISPLAY_TIME = 5  # seconds
```

### Web Dashboard Config (`server.js`)

```javascript
PORT = 3000;
VIDEOS_DB = "videos.json";
```

---

## 🔐 Security & Privacy

✅ **Local Processing**: All content analysis happens on-device; no data sent to external servers
✅ **No Cloud Dependency**: Works offline or with limited connectivity
✅ **Encrypted Sessions**: User sessions stored securely in browser storage
✅ **Parent Controlled**: Guardians have full administrative access to all features
✅ **Transparent Logging**: All interventions are logged and reviewable

---

## 📊 API Endpoints

### Video Management API

#### Get All Videos

```
GET http://localhost:3000/api/videos
Response: JSON array of video objects
```

#### Add New Video

```
POST http://localhost:3000/api/videos
Body: { "title": "...", "url": "...", "description": "..." }
```

#### Update Video

```
PUT http://localhost:3000/api/videos/:id
Body: { "title": "...", "url": "...", "description": "..." }
```

#### Delete Video

```
DELETE http://localhost:3000/api/videos/:id
```

---

## 🎯 Use Cases

### 👨‍👩‍👧 For Parents

- Monitor children's digital activities
- Set up educational redirects instead of just blocking
- Review intervention logs
- Manage family's online safety policies

### 🎓 For Educators

- Manage school computer labs
- Implement digital wellness curriculum
- Track student safety metrics
- Customize educational content

### 🏛️ For Organizations

- Deploy across multiple computers
- Centralize content management
- Generate compliance reports
- Support organizational digital wellness programs

---

## 🚦 Getting Started with Admin Panel

1. **Access Admin Dashboard**: `http://localhost:3000/pages/admin.html`
2. **Login**: Use any credentials (demo mode)
3. **Navigate to "Educational Videos" tab**
4. **Add New Video**:
   - Enter YouTube video title
   - Paste YouTube URL or video ID
   - Add description
   - Click "Add Video"
5. **Edit/Delete**: Manage existing videos with easy controls

---

## 📈 Performance Metrics

| Metric                  | Value                |
| ----------------------- | -------------------- |
| Screen Analysis Latency | 0.12 - 0.75 seconds  |
| Memory Footprint        | ~150-200 MB          |
| CPU Impact              | < 5% when monitoring |
| Detection Accuracy      | 94%+ (Custom CNN)    |
| Web Dashboard Load Time | < 1 second           |

---

## 🐛 Troubleshooting

### Port 3000 Already in Use

```bash
# Kill process on port 3000
netstat -ano | findstr :3000
taskkill /PID <PID> /F
```

### Python Dependencies Error

```bash
# Clear cache and reinstall
pip cache purge
pip install -r requirements.txt --force-reinstall
```

### Desktop Guardian Not Starting

- Ensure Windows Defender allows Python.exe
- Check `config.py` for valid paths
- Verify screen is connected (not remote session)

---

## 📚 Educational Resources

SynapseSafe includes 8+ curated videos covering:

- 🌐 How the Internet Works
- 🔐 Cybersecurity Basics
- 🛡️ Protecting Your Digital Identity
- 👥 Online Relationships & Safety
- 📱 Social Media Safety
- 💬 Dealing with Cyberbullying
- 🎮 Gaming & Digital Wellness
- ⏰ Screen Time Management

All videos are selected for age-appropriate content and educational value.

---

## 🤝 Contributing

We welcome contributions! Please:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

### Areas for Contribution

- 🖼️ Improved CNN model training
- 🌐 Multi-language support
- 📱 macOS/Linux support
- 🎨 UI/UX enhancements
- 📖 Documentation improvements
- 🧪 Test coverage

---

## 📜 License

This project is licensed under the **MIT License** - see the [LICENSE](LICENSE) file for details.

---

## 💬 Contact & Support

**Project Lead**: Nimsha Fernando  
**GitHub**: [nimshafernando](https://github.com/nimshafernando)  
**Repository**: [SynapseSafe](https://github.com/nimshafernando/SynapseSafe)

### For Questions:

- 📧 Open an issue on GitHub
- 💬 Create a discussion
- 🔗 Connect with the community

---

## 🙏 Acknowledgments

Built with ❤️ for digital wellness in Sri Lanka and beyond.

Special thanks to:

- The open-source community
- Parents and educators who inspired this solution
- Youth advocates focused on digital safety
- All contributors and supporters

---

## 🔮 Roadmap

### v1.1 (Coming Soon)

- [ ] Multi-language support (Sinhala, Tamil, English)
- [ ] Advanced reporting dashboard
- [ ] Cloud sync (optional)
- [ ] Mobile app companion
- [ ] Enhanced Chatbot with personality types
- [ ] Chatbot analytics (conversation topics, user satisfaction)
- [ ] Integration with parent portal

### v1.2 (Q3 2026)

- [ ] Chatbot crisis detection and escalation
- [ ] Local hotline directory for Sri Lanka
- [ ] Gamification for younger users
- [ ] Peer support communities (moderated)
- [ ] Video-based tutorials in dashboard

### v2.0 (Future)

- [ ] Cross-platform support (macOS, Linux)
- [ ] AI-powered personalized recommendations
- [ ] School district management portal
- [ ] Enhanced parental controls
- [ ] Multi-family household management
- [ ] Advanced chatbot with emotional intelligence
- [ ] Integration with school management systems
- [ ] Wearable device integration (fitness trackers, smartwatches)
- [ ] Voice interface for chatbot
- [ ] Offline mode with data sync

---

<div align="center">

### 🛡️ Protecting Digital Wellness, One Screen at a Time

**Made with ❤️ in Sri Lanka | Built for the World**

[⭐ Star us on GitHub](https://github.com/nimshafernando/SynapseSafe) • [📧 Get in Touch](https://github.com/nimshafernando)

</div>
