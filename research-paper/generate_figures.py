import os
import matplotlib.pyplot as plt
import matplotlib.patches as patches

OUTPUT_DIR = r"D:\Career_Advisor\Career-Advisor\research-paper\figures"
os.makedirs(OUTPUT_DIR, exist_ok=True)

plt.rcParams['font.sans-serif'] = 'Arial'
plt.rcParams['font.family'] = 'sans-serif'

def draw_box(ax, x, y, w, h, title, subtitle="", bg="#F8FAFC", border="#64748B", title_color="#0F172A", sub_color="#475569", title_size=9, sub_size=7.5, radius=0.015, lw=1.2):
    bbox = patches.FancyBboxPatch((x, y), w, h, boxstyle=f"round,pad=0.01,rounding_size={radius}",
                                  facecolor=bg, edgecolor=border, linewidth=lw)
    ax.add_patch(bbox)
    if title and subtitle:
        ax.text(x + w/2, y + h*0.62, title, ha='center', va='center', fontsize=title_size, fontweight='bold', color=title_color)
        ax.text(x + w/2, y + h*0.28, subtitle, ha='center', va='center', fontsize=sub_size, color=sub_color, multialignment='center')
    elif title:
        ax.text(x + w/2, y + h/2, title, ha='center', va='center', fontsize=title_size, fontweight='bold', color=title_color, multialignment='center')

def draw_arrow(ax, x1, y1, x2, y2, label="", color="#475569", lw=1.2, ls='-', label_offset=(0, 0.02), font_size=7):
    ax.annotate("", xy=(x2, y2), xytext=(x1, y1),
                arrowprops=dict(arrowstyle="-|>", color=color, lw=lw, linestyle=ls, shrinkA=3, shrinkB=3, mutation_scale=10))
    if label:
        mx = (x1 + x2) / 2 + label_offset[0]
        my = (y1 + y2) / 2 + label_offset[1]
        ax.text(mx, my, label, ha='center', va='center', fontsize=font_size, color=color,
                bbox=dict(boxstyle="square,pad=0.15", fc="white", ec="none", alpha=0.85))

# ==========================================
# FIGURE 1: Overall System Architecture
# ==========================================
def generate_fig1():
    fig, ax = plt.subplots(figsize=(7.5, 4.8), dpi=300)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis('off')

    # Background container panels
    # Layer 1: Client
    ax.add_patch(patches.FancyBboxPatch((0.02, 0.77), 0.96, 0.20, boxstyle="round,pad=0.01,rounding_size=0.015",
                                        facecolor="#EFF6FF", edgecolor="#BFDBFE", lw=1.5))
    ax.text(0.04, 0.93, "PRESENTATION LAYER (Next.js 14 App Router, React, TypeScript, Tailwind CSS)", fontsize=8.5, fontweight='bold', color="#1E40AF")

    draw_box(ax, 0.04, 0.79, 0.21, 0.12, "Student Portal", "Explore Careers, Quiz,\nRoadmap, Monaco DSA", bg="#FFFFFF", border="#3B82F6", title_color="#1E3A8A")
    draw_box(ax, 0.28, 0.79, 0.21, 0.12, "Mentorship Hub", "Discovery, Request,\nQ&A, 1-on-1 Chats", bg="#FFFFFF", border="#3B82F6", title_color="#1E3A8A")
    draw_box(ax, 0.52, 0.79, 0.21, 0.12, "Analytics & Tools", "Resume ATS, Mock Int.,\nPlanner, Coach", bg="#FFFFFF", border="#3B82F6", title_color="#1E3A8A")
    draw_box(ax, 0.76, 0.79, 0.20, 0.12, "Admin Portal", "Mentor Review, Capacity,\nAudit Logs, Telemetry", bg="#FFFFFF", border="#3B82F6", title_color="#1E3A8A")

    # Layer 2: API Gateway & Security
    ax.add_patch(patches.FancyBboxPatch((0.02, 0.53), 0.96, 0.20, boxstyle="round,pad=0.01,rounding_size=0.015",
                                        facecolor="#F0FDF4", edgecolor="#BBF7D0", lw=1.5))
    ax.text(0.04, 0.69, "SECURITY & API GATEWAY LAYER (Spring Security 6, JWT Filter, CORS, Method Security)", fontsize=8.5, fontweight='bold', color="#166534")

    draw_box(ax, 0.04, 0.55, 0.28, 0.12, "Stateless Authentication", "JWT (RFC 7519) + BCrypt\nCustomUserDetails Context", bg="#FFFFFF", border="#10B981", title_color="#065F46")
    draw_box(ax, 0.35, 0.55, 0.29, 0.12, "Access Control & Dispatch", "RBAC (USER / MENTOR / ADMIN)\nREST Endpoints & Validation", bg="#FFFFFF", border="#10B981", title_color="#065F46")
    draw_box(ax, 0.67, 0.55, 0.29, 0.12, "WebSocket / WebRTC Handler", "STOMP Over SockJS Signaling\nP2P Video/Audio Mesh", bg="#FFFFFF", border="#10B981", title_color="#065F46")

    # Layer 3: Application Services
    ax.add_patch(patches.FancyBboxPatch((0.02, 0.26), 0.96, 0.23, boxstyle="round,pad=0.01,rounding_size=0.015",
                                        facecolor="#FAF5FF", edgecolor="#E9D5FF", lw=1.5))
    ax.text(0.04, 0.45, "APPLICATION SERVICES LAYER (Java 17, Spring Boot 3.3.4 Subsystems)", fontsize=8.5, fontweight='bold', color="#6B21A8")

    draw_box(ax, 0.04, 0.28, 0.17, 0.15, "Career Catalog", "7 B.Tech Tracks\nCompetencies &\nPrereqs Graph", bg="#FFFFFF", border="#8B5CF6", title_color="#581C87")
    draw_box(ax, 0.23, 0.28, 0.17, 0.15, "Assessment & RM", "Adaptive Quiz\nTopological Sort\nSchedule Engine", bg="#FFFFFF", border="#8B5CF6", title_color="#581C87")
    draw_box(ax, 0.42, 0.28, 0.17, 0.15, "DSA & Progress", "14 Curated Problems\nTelemetry Engine\nWeekly Planner", bg="#FFFFFF", border="#8B5CF6", title_color="#581C87")
    draw_box(ax, 0.61, 0.28, 0.17, 0.15, "Mentorship Engine", "Capacity Config\nRequest Lifecycle\nMessaging Bridge", bg="#FFFFFF", border="#8B5CF6", title_color="#581C87")
    draw_box(ax, 0.80, 0.28, 0.17, 0.15, "AI & Intelligence", "UserAiContextService\nResume ATS Parser\nMock Interview Engine", bg="#FFFFFF", border="#8B5CF6", title_color="#581C87")

    # Layer 4: Persistence & Cloud Infrastructure
    ax.add_patch(patches.FancyBboxPatch((0.02, 0.02), 0.96, 0.20, boxstyle="round,pad=0.01,rounding_size=0.015",
                                        facecolor="#FFFBEB", edgecolor="#FDE68A", lw=1.5))
    ax.text(0.04, 0.18, "PERSISTENCE & CLOUD DEPLOYMENT (Railway Managed MySQL 8.0 & Vercel Edge)", fontsize=8.5, fontweight='bold', color="#92400E")

    draw_box(ax, 0.04, 0.04, 0.43, 0.12, "MySQL 8.0 Relational Database (Railway)", "26 Core Tables: Users, Mentors, Roadmaps, Milestones, Problems, Audits", bg="#FFFFFF", border="#F59E0B", title_color="#78350F")
    draw_box(ax, 0.50, 0.04, 0.23, 0.12, "External AI Provider", "Google Gemini API\n(Context-Aware Advisory)", bg="#FFFFFF", border="#F59E0B", title_color="#78350F")
    draw_box(ax, 0.75, 0.04, 0.22, 0.12, "Cloud Hosting", "Frontend: Vercel CDN\nBackend: Railway Spring", bg="#FFFFFF", border="#F59E0B", title_color="#78350F")

    # Inter-layer arrows
    draw_arrow(ax, 0.5, 0.77, 0.5, 0.73, "HTTPS / REST API / WSS", color="#2563EB", lw=1.5)
    draw_arrow(ax, 0.5, 0.53, 0.5, 0.49, "Authorized Principals", color="#166534", lw=1.5)
    draw_arrow(ax, 0.35, 0.26, 0.35, 0.22, "Spring Data JPA / Hibernate", color="#6B21A8", lw=1.5)
    draw_arrow(ax, 0.65, 0.26, 0.65, 0.22, "OpenAI-Compatible REST", color="#92400E", lw=1.5)

    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, "fig1_system_architecture.png"), bbox_inches='tight', dpi=300)
    plt.close()

# ==========================================
# FIGURE 2: Client-Server Interaction
# ==========================================
def generate_fig2():
    fig, ax = plt.subplots(figsize=(7.2, 4.2), dpi=300)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis('off')

    # Columns: Client (Next.js), Filter/Security, Service/Engine, Database (MySQL)
    col_w = 0.20
    draw_box(ax, 0.03, 0.82, col_w, 0.12, "Next.js Frontend", "React Client Components", bg="#EFF6FF", border="#3B82F6")
    draw_box(ax, 0.28, 0.82, col_w, 0.12, "Spring Security", "JwtAuthFilter & RBAC", bg="#F0FDF4", border="#10B981")
    draw_box(ax, 0.53, 0.82, col_w, 0.12, "Spring Boot API", "Controllers & Services", bg="#FAF5FF", border="#8B5CF6")
    draw_box(ax, 0.78, 0.82, col_w, 0.12, "Railway MySQL 8.0", "JPA Repositories", bg="#FFFBEB", border="#F59E0B")

    # Vertical lifelines
    for cx in [0.13, 0.38, 0.63, 0.88]:
        ax.plot([cx, cx], [0.10, 0.82], color="#CBD5E1", linestyle="--", lw=1)

    # Step 1: POST /api/auth/login
    draw_arrow(ax, 0.13, 0.74, 0.38, 0.74, "1. POST /api/auth/login", color="#2563EB", label_offset=(0, 0.025))
    draw_arrow(ax, 0.38, 0.70, 0.63, 0.70, "2. Authenticate credentials", color="#475569", label_offset=(0, 0.025))
    draw_arrow(ax, 0.63, 0.66, 0.88, 0.66, "3. Query User & Hash", color="#475569", label_offset=(0, 0.025))
    draw_arrow(ax, 0.88, 0.62, 0.63, 0.62, "4. Return User entity", color="#475569", label_offset=(0, 0.025))
    draw_arrow(ax, 0.63, 0.58, 0.13, 0.58, "5. HTTP 200 + Bearer JWT Token", color="#166534", label_offset=(0, 0.025))

    # Step 2: GET /api/roadmaps/personalized
    draw_arrow(ax, 0.13, 0.48, 0.38, 0.48, "6. GET /api/roadmaps/personalized (Bearer JWT)", color="#2563EB", label_offset=(0, 0.025))
    draw_arrow(ax, 0.38, 0.44, 0.38, 0.40, "7. Validate JWT Signature & Roles", color="#166534", label_offset=(0.10, 0.01))
    draw_arrow(ax, 0.38, 0.36, 0.63, 0.36, "8. Forward UserDetails Principal", color="#475569", label_offset=(0, 0.025))
    draw_arrow(ax, 0.63, 0.31, 0.88, 0.31, "9. Fetch active roadmap & milestones", color="#475569", label_offset=(0, 0.025))
    draw_arrow(ax, 0.88, 0.26, 0.63, 0.26, "10. Return entity graph", color="#475569", label_offset=(0, 0.025))
    draw_arrow(ax, 0.63, 0.20, 0.13, 0.20, "11. HTTP 200 (PersonalizedRoadmapDto) or 204", color="#166534", label_offset=(0, 0.025))

    # Client-side state rendering
    ax.text(0.13, 0.12, "Render Personalized Tree\nor Empty Catalog State", ha='center', va='center', fontsize=7.5,
            fontweight='bold', color="#1E3A8A", bbox=dict(boxstyle="round,pad=0.3", fc="#EFF6FF", ec="#93C5FD"))

    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, "fig2_client_server_interaction.png"), bbox_inches='tight', dpi=300)
    plt.close()

# ==========================================
# FIGURE 3: Student User Journey
# ==========================================
def generate_fig3():
    fig, ax = plt.subplots(figsize=(7.2, 4.0), dpi=300)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis('off')

    # Row 1: Onboarding & Exploration
    draw_box(ax, 0.03, 0.65, 0.19, 0.24, "1. Registration", "Student Profile Setup\nRole: ROLE_USER\nInitial Goal: Unassigned", bg="#EFF6FF", border="#3B82F6")
    draw_box(ax, 0.28, 0.65, 0.20, 0.24, "2. Career Explorer", "Browse 7 B.Tech Tracks\nReview Tech Stack &\nSalary Market Insights", bg="#EFF6FF", border="#3B82F6")
    draw_box(ax, 0.54, 0.65, 0.20, 0.24, "3. Skill Assessment", "Adaptive Questioning\nProficiency Baseline\nIdentified Skill Gaps", bg="#F0FDF4", border="#10B981")
    draw_box(ax, 0.79, 0.65, 0.18, 0.24, "4. Roadmap Gen.", "Topological Node Order\nPrerequisite Resolution\nMilestone Hours/Dates", bg="#FAF5FF", border="#8B5CF6")

    draw_arrow(ax, 0.22, 0.77, 0.28, 0.77, "", color="#2563EB", lw=1.5)
    draw_arrow(ax, 0.48, 0.77, 0.54, 0.77, "", color="#2563EB", lw=1.5)
    draw_arrow(ax, 0.74, 0.77, 0.79, 0.77, "", color="#10B981", lw=1.5)

    # Downward transition
    draw_arrow(ax, 0.88, 0.65, 0.88, 0.48, "Schedule Set", color="#8B5CF6", lw=1.5)

    # Row 2: Learning, Practice & Mentorship
    draw_box(ax, 0.79, 0.18, 0.18, 0.24, "5. Practice & DSA", "14 Curated Problems\nMonaco Code Editor\nTest Case Validation", bg="#FFFBEB", border="#F59E0B")
    draw_box(ax, 0.54, 0.18, 0.20, 0.24, "6. Mentorship Hub", "Discover Top Mentors\nSubmit Mentorship Req.\n1-on-1 Real-Time Chat", bg="#EFF6FF", border="#3B82F6")
    draw_box(ax, 0.28, 0.18, 0.20, 0.24, "7. Adaptive Reassess", "Measure Skill Deltas\nReview RM Proposals\nApprove State Updates", bg="#F0FDF4", border="#10B981")
    draw_box(ax, 0.03, 0.18, 0.19, 0.24, "8. Progress Telemetry", "Unified Dashboard\nVelocity Tracking\nAI Progress Coach", bg="#FAF5FF", border="#8B5CF6")

    draw_arrow(ax, 0.79, 0.30, 0.74, 0.30, "Topic Mastery", color="#F59E0B", lw=1.5)
    draw_arrow(ax, 0.54, 0.30, 0.48, 0.30, "Guidance", color="#2563EB", lw=1.5)
    draw_arrow(ax, 0.28, 0.30, 0.22, 0.30, "Adaptive Delta", color="#10B981", lw=1.5)

    # Feedback loop arrow from 8 back to 2/3
    ax.annotate("", xy=(0.12, 0.65), xytext=(0.12, 0.42),
                arrowprops=dict(arrowstyle="-|>", color="#6B21A8", lw=1.5, linestyle=":", shrinkA=2, shrinkB=2, mutation_scale=10))
    ax.text(0.12, 0.53, "Continuous Feedback &\nAdaptive Calibration", ha='center', va='center', fontsize=7, color="#6B21A8",
            bbox=dict(boxstyle="round,pad=0.2", fc="white", ec="#D8B4FE"))

    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, "fig3_student_journey.png"), bbox_inches='tight', dpi=300)
    plt.close()

# ==========================================
# FIGURE 4: Assessment-to-Roadmap Workflow
# ==========================================
def generate_fig4():
    fig, ax = plt.subplots(figsize=(7.5, 4.2), dpi=300)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis('off')

    # Steps in workflow
    draw_box(ax, 0.03, 0.65, 0.20, 0.26, "Career Track & Tech", "Catalog: Selected Career\nTarget Technologies\nBaseline Competencies", bg="#EFF6FF", border="#3B82F6")
    draw_box(ax, 0.27, 0.65, 0.21, 0.26, "Assessment Session", "Multi-question Session\nProficiency Scoring\nTested-out Filtering", bg="#F0FDF4", border="#10B981")
    draw_box(ax, 0.52, 0.65, 0.21, 0.26, "Prerequisite Graph", "Competency Prereq G=(V,E)\nCycle Detection & TopoSort\nMilestone Structuring", bg="#FAF5FF", border="#8B5CF6")
    draw_box(ax, 0.77, 0.65, 0.20, 0.26, "Initial Roadmap", "Milestones & Steps\nDaily Study Pacing\nTarget Completion Dates", bg="#FFFBEB", border="#F59E0B")

    draw_arrow(ax, 0.23, 0.78, 0.27, 0.78, "Candidate Goal", color="#2563EB", lw=1.4)
    draw_arrow(ax, 0.48, 0.78, 0.52, 0.78, "Skill Proficiencies", color="#10B981", lw=1.4)
    draw_arrow(ax, 0.73, 0.78, 0.77, 0.78, "Sorted Nodes", color="#8B5CF6", lw=1.4)

    # Adaptive loop at bottom
    draw_box(ax, 0.77, 0.12, 0.20, 0.26, "Milestone Evidence", "Project Evidence Submissions\nStatus Toggle (DONE)\nReal-time Progress %", bg="#FFFBEB", border="#F59E0B")
    draw_box(ax, 0.52, 0.12, 0.21, 0.26, "Adaptive Reassessment", "Reassessment Session\nDelta Comparison Engine\nSkill Evolution Score", bg="#F0FDF4", border="#10B981")
    draw_box(ax, 0.27, 0.12, 0.21, 0.26, "Update Proposal", "RoadmapUpdateProposal\nChange Items (Tested Out)\nOptimistic Lock (@Version)", bg="#EFF6FF", border="#3B82F6")
    draw_box(ax, 0.03, 0.12, 0.20, 0.26, "Student Approval", "Explicit Student Review\nAudit Revision Created\nRoadmap Updated", bg="#FAF5FF", border="#8B5CF6")

    draw_arrow(ax, 0.87, 0.65, 0.87, 0.38, "Learning Execution", color="#F59E0B", lw=1.4)
    draw_arrow(ax, 0.77, 0.25, 0.73, 0.25, "Milestone Mastered", color="#10B981", lw=1.4)
    draw_arrow(ax, 0.52, 0.25, 0.48, 0.25, "Score Improvements", color="#2563EB", lw=1.4)
    draw_arrow(ax, 0.27, 0.25, 0.23, 0.25, "Proposal Review", color="#8B5CF6", lw=1.4)
    draw_arrow(ax, 0.13, 0.38, 0.13, 0.65, "Applied Revisions", color="#2563EB", lw=1.4, ls="--")

    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, "fig4_assessment_roadmap_workflow.png"), bbox_inches='tight', dpi=300)
    plt.close()

# ==========================================
# FIGURE 5: Mentorship Workflow & Capacity
# ==========================================
def generate_fig5():
    fig, ax = plt.subplots(figsize=(7.5, 4.2), dpi=300)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis('off')

    # Top: Mentor Governance
    draw_box(ax, 0.03, 0.66, 0.28, 0.25, "Admin Capacity Settings", "PlatformSetting Table\nmin_mentees, max_mentees\nDefault Policy (e.g. 1 to 10)", bg="#EFF6FF", border="#3B82F6")
    draw_box(ax, 0.36, 0.66, 0.28, 0.25, "Mentor Onboarding", "Profile, Experience, Links\nSelects Max Mentees (within bounds)\nStatus: APPLIED", bg="#F0FDF4", border="#10B981")
    draw_box(ax, 0.69, 0.66, 0.28, 0.25, "Admin Verification", "Admin Reviews Profile\nAction: VERIFIED or REJECTED\nAudit Log Logged", bg="#FAF5FF", border="#8B5CF6")

    draw_arrow(ax, 0.31, 0.78, 0.36, 0.78, "Capacity Bounds", color="#2563EB", lw=1.4)
    draw_arrow(ax, 0.64, 0.78, 0.69, 0.78, "Submit Application", color="#10B981", lw=1.4)

    # Bottom: Request Lifecycle & Capacity Check
    draw_box(ax, 0.03, 0.15, 0.26, 0.32, "Student Request", "Student browses active mentors\nSubmits MentorshipRequest\nStatus: PENDING\n(Zero active capacity used)", bg="#FFFBEB", border="#F59E0B")
    draw_box(ax, 0.36, 0.15, 0.28, 0.32, "Capacity Gate & Review", "Mentor checks Pending list\nIF activeCount >= maxMentees:\n  BLOCK ACCEPT (Capacity Full)\nELSE: Allowed to Accept", bg="#FEE2E2", border="#EF4444", title_color="#991B1B")
    draw_box(ax, 0.70, 0.15, 0.27, 0.32, "Active Mentorship", "Status -> ACCEPTED\nConsumes 1 Active Capacity Slot\nAuto-provisions Conversation\nReal-Time 1-on-1 Messaging", bg="#F0FDF4", border="#10B981")

    draw_arrow(ax, 0.83, 0.66, 0.83, 0.52, "Becomes Available", color="#10B981", lw=1.4)
    draw_arrow(ax, 0.29, 0.31, 0.36, 0.31, "Submit Request", color="#F59E0B", lw=1.4)
    draw_arrow(ax, 0.64, 0.31, 0.70, 0.31, "Accept (Within Cap)", color="#10B981", lw=1.4)

    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, "fig5_mentorship_workflow.png"), bbox_inches='tight', dpi=300)
    plt.close()

# ==========================================
# FIGURE 6: RBAC & Security Architecture
# ==========================================
def generate_fig6():
    fig, ax = plt.subplots(figsize=(7.5, 4.0), dpi=300)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis('off')

    # Roles on left
    draw_box(ax, 0.03, 0.72, 0.22, 0.20, "Role: ROLE_USER", "Enrolled B.Tech Student\nOwn Profile, Assessments,\nRoadmap, DSA Practice", bg="#EFF6FF", border="#3B82F6")
    draw_box(ax, 0.03, 0.42, 0.22, 0.20, "Role: ROLE_MENTOR", "Verified Industry Mentor\nMentorship Requests,\nMentees, Dedicated Chat", bg="#F0FDF4", border="#10B981")
    draw_box(ax, 0.03, 0.12, 0.22, 0.20, "Role: ROLE_ADMIN", "System Administrator\nMentor Approval, Capacity,\nAudit Logs, Telemetry", bg="#FAF5FF", border="#8B5CF6")

    # Security Interceptor in Center
    draw_box(ax, 0.33, 0.25, 0.28, 0.55, "Spring Security Boundary", "Bearer JWT Header (RFC 7519)\nJwtAuthenticationFilter\nCustomUserDetails Principal\nMethod Security: @PreAuthorize\nCORS Allowed Origins Filtering", bg="#F8FAFC", border="#475569")

    # Protected Resources on Right
    draw_box(ax, 0.69, 0.72, 0.28, 0.20, "/api/roadmaps/**, /api/problems/**", "Student Personal Data & DSA\nOwnership Checks: user.id == principal\n403 Forbidden on Escalation", bg="#EFF6FF", border="#3B82F6")
    draw_box(ax, 0.69, 0.42, 0.28, 0.20, "/api/mentorship/requests/**", "Mentor Management Endpoints\nCapacity Validation\n1-on-1 Conversation Channel", bg="#F0FDF4", border="#10B981")
    draw_box(ax, 0.69, 0.12, 0.28, 0.20, "/api/admin/**", "Strictly hasRole('ADMIN')\nAudit Trail Persistence\nPlatform Configuration", bg="#FAF5FF", border="#8B5CF6")

    draw_arrow(ax, 0.25, 0.82, 0.33, 0.65, "", color="#2563EB", lw=1.3)
    draw_arrow(ax, 0.25, 0.52, 0.33, 0.52, "", color="#10B981", lw=1.3)
    draw_arrow(ax, 0.25, 0.22, 0.33, 0.38, "", color="#8B5CF6", lw=1.3)

    draw_arrow(ax, 0.61, 0.65, 0.69, 0.82, "Authorized Access", color="#2563EB", lw=1.3)
    draw_arrow(ax, 0.61, 0.52, 0.69, 0.52, "Authorized Access", color="#10B981", lw=1.3)
    draw_arrow(ax, 0.61, 0.38, 0.69, 0.22, "Authorized Access", color="#8B5CF6", lw=1.3)

    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, "fig6_rbac_architecture.png"), bbox_inches='tight', dpi=300)
    plt.close()

if __name__ == "__main__":
    print("Generating Figure 1: Overall System Architecture...")
    generate_fig1()
    print("Generating Figure 2: Client-Server Interaction...")
    generate_fig2()
    print("Generating Figure 3: Student User Journey...")
    generate_fig3()
    print("Generating Figure 4: Assessment-to-Roadmap Workflow...")
    generate_fig4()
    print("Generating Figure 5: Mentorship Workflow & Capacity...")
    generate_fig5()
    print("Generating Figure 6: RBAC Architecture...")
    generate_fig6()
    print("All 6 architecture diagrams generated successfully at 300 DPI!")
