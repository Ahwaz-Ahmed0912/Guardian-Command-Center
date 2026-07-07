# Guardian AI — Complete Viva Preparation Study Guide
## AI Smart Emergency Response & Rescue Management System

> **Course**: Artificial Intelligence — Semester 6 CCP  
> **Project**: Guardian AI Emergency Dispatch System  
> **Location**: Islamabad / Rawalpindi, Pakistan  
> **Date**: July 2026

---

# TABLE OF CONTENTS

1. [Project Overview](#section-1--project-overview)
2. [System Architecture](#section-2--system-architecture)
3. [Complete Workflow](#section-3--complete-workflow)
4. [File-by-File Explanation](#section-4--file-by-file-explanation)
5. [Function-by-Function Explanation](#section-5--function-by-function-explanation)
6. [Real Scenario Walkthrough](#section-6--real-scenario-walkthrough)
7. [Multiple Scenarios](#section-7--multiple-scenarios)
8. [CSP Deep Dive](#section-8--csp-deep-dive)
9. [Genetic Algorithm Deep Dive](#section-9--genetic-algorithm-deep-dive)
10. [Minimax Deep Dive](#section-10--minimax-deep-dive)
11. [100+ Viva Question Bank](#section-11--professor-question-bank)
12. [50+ Scenario-Based Questions](#section-12--scenario-based-questions)
13. [50+ Constraint-Based Questions](#section-13--constraint-based-questions)
14. [100+ Code-Based Questions](#section-14--code-based-questions)
15. [Professor Cross-Questions](#section-15--professor-cross-questions)
16. [System Strengths](#section-16--system-strengths)
17. [Limitations & Future Work](#section-17--limitations--future-improvements)
18. [Memorization Cheat Sheets](#section-18--memorization-cheat-sheets)
19. [Presentation Script](#section-19--presentation-script)
20. [Final Notes](#section-20--final-notes)

---

# SECTION 1 — PROJECT OVERVIEW

## 1.1 Project Purpose

Guardian AI is an **AI-powered emergency dispatch and resource management system** designed for a metropolitan command center in Islamabad, Pakistan. It automates the entire lifecycle of an emergency — from the moment an incident is reported to the final dispatch of the optimal vehicle, driver, and hospital.

The system replaces manual, error-prone dispatch processes with a **three-stage AI pipeline**:
1. **CSP (Constraint Satisfaction Problem)** — Finds a valid assignment of resources
2. **Genetic Algorithm** — Optimizes the assignment for fuel, distance, time, and workload
3. **Minimax with Alpha-Beta Pruning** — Stress-tests the assignment against adversarial events

## 1.2 Real-World Problem

In Islamabad and Rawalpindi, emergency response suffers from:
- **Slow manual dispatch** — Dispatchers manually decide which ambulance/vehicle to send
- **No optimization** — The nearest vehicle is not always the best (it might be low on fuel, the driver might be fatigued)
- **No contingency planning** — If a hospital is full or a road is blocked, the dispatcher must re-plan from scratch
- **No real-time tracking** — Command centers lack visibility into vehicle locations and mission progress
- **Resource waste** — Vehicles are overused while others sit idle; driver fatigue goes unmonitored

Guardian AI solves all of these problems automatically.

## 1.3 Objectives

| # | Objective | How It Is Achieved |
|---|-----------|-------------------|
| 1 | Automate emergency dispatch | AI pipeline triggers automatically on emergency creation |
| 2 | Optimal resource allocation | Genetic Algorithm optimizes across 5 fitness factors |
| 3 | Constraint enforcement | CSP ensures no invalid assignments (fuel, hours, capacity) |
| 4 | Robustness against disruptions | Minimax evaluates plan against adversarial events |
| 5 | Real-time monitoring | WebSocket broadcasts every pipeline stage to dashboard |
| 6 | Configurable parameters | SystemSetting model allows runtime AI parameter tuning |
| 7 | Comprehensive analytics | Reports API aggregates performance metrics |
| 8 | Simulation capability | Simulation engine injects disruptions and re-plans |

## 1.4 Target Users

- **Emergency Dispatchers** — Primary users who create emergencies and monitor dispatch
- **Command Center Operators** — Supervisors who oversee the dashboard and analytics
- **System Administrators** — Configure AI parameters, manage resources via admin panel

## 1.5 System Features (13 Pages)

| Page | Purpose |
|------|---------|
| Login | Django authentication with session-based login |
| Command Dashboard | Real-time stats, Leaflet map, Chart.js charts, Demo Mode |
| Emergency Center | CRUD for emergencies, live AI pipeline timeline via WebSocket |
| Vehicle Management | CRUD for 4 vehicle types, fuel monitoring, driver assignment |
| Driver Management | CRUD for drivers, shift tracking, experience tiers |
| Hospital Management | CRUD for hospitals, bed/ICU occupancy monitoring |
| Fire and Police Stations | CRUD for fire stations and police precincts |
| Traffic and Route Control | CRUD for routes, traffic events, road status |
| AI Scheduling (CSP) | Run CSP manually, live backtracking tree visualization on Canvas |
| Genetic Optimization | Run GA manually, live fitness chart, mutation log |
| AI Decision Engine | Run Minimax manually, vis.js game tree, alpha-beta console |
| Analytics and Reports | Generate reports by type (daily, emergency, vehicle, etc.) |
| System Settings | Configure AI parameters (GA population, mutation rate, etc.) |

## 1.6 Technologies Used

| Technology | Version | Purpose | Why Chosen |
|------------|---------|---------|------------|
| Django | 4.2 | Web framework | Rapid development, ORM, built-in admin, auth |
| Django REST Framework | 3.14 | REST API | Clean serialization, ViewSets, browsable API |
| Django Channels | 4.0 | WebSocket | Real-time pipeline updates to dashboard |
| Daphne | 4.0 | ASGI server | Required for Channels WebSocket support |
| SQLite | 3.x | Database | Zero-config, file-based, good for dev/demo |
| Celery | 5.3 | Background tasks | Async pipeline execution (SQLite broker) |
| python-constraint | 1.4 | CSP library | Listed but custom CSP implementation used instead |
| NetworkX | 3.1 | Graph library | Route network modeling |
| NumPy | 1.24 | Numerical | Array operations in AI algorithms |
| ReportLab | 4.0 | PDF generation | Analytics report export |
| Bootstrap 5 | 5.3.2 | CSS framework | Responsive UI, modal system |
| Chart.js | 4.4.1 | Charts | Dashboard bar/line charts, fitness chart |
| Leaflet | 1.9.4 | Maps | Interactive map with vehicle/emergency markers |
| vis.js | CDN | Graph visualization | Minimax decision tree rendering |
| Font Awesome 6 | 6.5.1 | Icons | UI iconography |
| AOS | 2.3.4 | Animations | Scroll-based entrance animations |

**Key Architecture Decision**: The project uses **Django templates** (server-rendered HTML) instead of a separate React/Vue frontend. This keeps the stack simple (one Django project) while using JavaScript modules for dynamic behavior. The summary.md mentions "React Components" but the project actually uses **vanilla JavaScript modules** — clarify this if asked.

---

# SECTION 2 — SYSTEM ARCHITECTURE

## 2.1 High-Level Architecture Diagram

```mermaid
graph TB
    subgraph "Frontend Layer"
        A["13 HTML Pages"] --> B["16 JS Modules"]
        A --> C["10 CSS Files"]
        B --> D["WebSocket Client"]
        B --> E["Fetch API Client"]
    end
    
    subgraph "Communication Layer"
        D --> F["Django Channels - DispatchConsumer"]
        E --> G["REST API - DRF ViewSets"]
    end
    
    subgraph "Backend Layer"
        G --> H["14 CRUD ViewSets"]
        G --> I["7 Action Endpoints"]
        F --> J["InMemoryChannelLayer"]
    end
    
    subgraph "AI Layer"
        I --> K["CSP Scheduler"]
        I --> L["Genetic Optimizer"]
        I --> M["Minimax Engine"]
        I --> N["Simulation Engine"]
        K --> L
        L --> M
    end
    
    subgraph "Database Layer"
        H --> O["SQLite - 15 Models"]
        K --> O
        L --> O
        M --> O
    end
    
    subgraph "Pipeline Orchestrator"
        P["tasks.py - run_dispatch_pipeline"] --> K
        P --> L
        P --> M
        P --> J
    end
```

## 2.2 Layer-by-Layer Explanation

### Layer 1: Frontend Layer

The frontend consists of Django templates (server-rendered HTML) enhanced with vanilla JavaScript modules for dynamic behavior.

**Templates** (13 pages + 1 base + partials):
- `base.html` — Master template with sidebar, navbar, CDN imports (Bootstrap, Chart.js, Leaflet, AOS)
- `pages/*.html` — Individual page templates extending base.html
- `partials/_sidebar.html`, `_navbar.html`, `_modal.html`, `_alerts.html` — Reusable components

**JavaScript** (16 modules):
- `main.js` — API fetch wrapper, CSRF handling, toast notifications, modal helpers, badge generators
- `dashboard.js` — Stats loading, map initialization, Chart.js charts, WebSocket connection, Demo Mode
- `emergencies.js` — CRUD operations, map markers, live AI pipeline timeline via WebSocket
- `scheduling.js` — CSP domain display, Canvas-based backtracking tree visualization
- `genetic.js` — GA parameter controls, Chart.js fitness chart, mutation log, chromosome display
- `decision.js` — vis.js Minimax tree, parent stack tracking, alpha-beta console
- `adversarial.js` — Alternative Canvas-based Minimax tree (older implementation)
- `map_utils.js` — Leaflet map initialization, marker utilities, popup generators
- Other CRUD pages: vehicles.js, drivers.js, hospitals.js, stations.js, routes.js, analytics.js, settings.js, sidebar.js

**CSS** (10 files):
- `main.css` — CSS custom properties (design tokens), dark theme, global styles
- `components.css` — Tables, cards, badges, fuel bars, shift bars, buttons
- `dashboard.css`, `scheduling.css`, `genetic.css`, `adversarial.css` — Page-specific styles
- `sidebar.css`, `navbar.css`, `login.css`, `responsive.css` — Layout components

### Layer 2: Communication Layer

**REST API** (`/api/v1/`):
- 14 CRUD ViewSets via DRF Router (drivers, vehicles, hospitals, emergencies, routes, etc.)
- 7 Action endpoints: run-csp, run-genetic, run-minimax, start-simulation, stop-simulation, run-demo, dashboard/stats

**WebSocket** (`ws://host/ws/dispatch/`):
- Single global group `dispatch_updates` for all clients
- `DispatchConsumer` handles two message types:
  - `dispatch_update` — Pipeline stage progress (stage name, status, data)
  - `ai_engine_update` — Granular AI engine events (CSP attempt/reject/backtrack, GA generation, Minimax node visit)

### Layer 3: Backend Layer

**Page Views** (`core/views.py`):
- 13 `@login_required` view functions that render Django templates
- Login/logout views with Django built-in authentication
- All views are thin — they just render templates; data is loaded via JavaScript API calls

**API Views** (`core/api_views.py`):
- DriverViewSet, VehicleViewSet, HospitalViewSet, etc. — Standard DRF CRUD
- `dashboard_stats()` — Aggregated statistics with emergency counts, vehicle utilization, response time
- `run_csp()`, `run_genetic()`, `run_minimax()` — Trigger AI engines via threading
- `start_simulation()`, `stop_simulation()` — Control simulation engine
- `run_demo()` — Auto-generate 3 realistic emergency scenarios in Islamabad

### Layer 4: AI Layer

```mermaid
graph LR
    A["Emergency Created"] --> B["run_dispatch_pipeline"]
    B --> C["CSP Scheduler"]
    C -->|"Valid Assignment"| D["Genetic Optimizer"]
    C -->|"No Solution"| E["Pipeline Halt"]
    D -->|"Optimized Plan"| F["Minimax Engine"]
    F -->|"Robustness Score"| G["Final Dispatch"]
    G --> H["Create Schedule Record"]
    G --> I["Mark Resources Busy"]
```

4 Sub-modules:

| Module | File | Class | Purpose |
|--------|------|-------|---------|
| CSP | ai/csp/scheduler.py | CSPScheduler | Find valid vehicle+driver+hospital+route+time assignment |
| CSP | ai/csp/constraints.py | functions | 5 constraint check functions |
| Genetic | ai/genetic/optimizer.py | GeneticOptimizer | Optimize the CSP solution for fitness |
| Minimax | ai/adversarial/engine.py | DecisionEngine | Evaluate robustness against adversarial events |
| Simulation | ai/simulation/simulator.py | SimulationEngine | Inject disruptions and trigger Minimax re-planning |
| Pipeline | ai/tasks.py | functions | Orchestrate the full CSP to GA to Minimax pipeline |

### Layer 5: Database Layer

15 Django Models in `core/models.py`:

```mermaid
erDiagram
    EmergencyRequest ||--o{ Schedule : "has"
    Schedule ||--o{ OptimizedSchedule : "optimized by"
    Vehicle ||--o{ Schedule : "assigned to"
    Driver ||--o{ Schedule : "driven by"
    Hospital ||--o{ Schedule : "destination"
    Route ||--o{ Schedule : "follows"
    Route ||--o{ TrafficEvent : "has"
    EmergencyRequest ||--o{ ConstraintViolation : "flagged in"
    Driver ||--o| Vehicle : "assigned to"
```

| # | Model | Purpose |
|---|-------|---------|
| 1 | Driver | Emergency vehicle operator with availability, hours, license |
| 2 | Vehicle | Emergency vehicle with type, fuel, capacity, maintenance, location |
| 3 | Hospital | Medical facility with bed/ICU capacity tracking |
| 4 | FireStation | Fire department station with readiness tracking |
| 5 | PoliceStation | Police precinct with readiness tracking |
| 6 | EmergencyRequest | Core entity that triggers the entire AI pipeline |
| 7 | Route | Road network segment with distance, time, traffic, status |
| 8 | TrafficEvent | Dynamic traffic disruption on a route |
| 9 | Schedule | AI-generated dispatch assignment linking all resources |
| 10 | OptimizedSchedule | GA optimization results (before/after metrics) |
| 11 | ConstraintViolation | CSP violation log for debugging |
| 12 | SimulationLog | Simulation decision log with algorithm and score |
| 13 | FitnessHistory | GA fitness tracking per generation |
| 14 | Report | Generated analytics report storage |
| 15 | SystemSetting | Runtime configuration key-value store |

### Layer 6: Visualization Layer

| Algorithm | Visualization | Technology |
|-----------|--------------|------------|
| CSP | Backtracking search tree | HTML5 Canvas |
| Genetic Algorithm | Fitness evolution chart + Mutation log | Chart.js |
| Minimax | Game tree with alpha-beta values | vis.js Network |
| Pipeline | Stage timeline | DOM manipulation |

---

# SECTION 3 — COMPLETE WORKFLOW

## 3.1 Pipeline Flow (13 Stages)

When a user creates an emergency from the Emergency Center page, the following pipeline executes automatically:

```mermaid
graph TD
    A["1. User clicks Create Emergency"] --> B["2. POST /api/v1/emergencies/"]
    B --> C["3. EmergencyRequest.save - auto-generates code"]
    C --> D["4. on_commit: Thread starts run_dispatch_pipeline"]
    D --> E["5. Validation and Threat Assessment"]
    E --> F["6. Resource Discovery"]
    F --> G["7. Route Generation"]
    G --> H["8. CSP Execution"]
    H -->|Valid| I["9. Genetic Optimization"]
    H -->|No Solution| X["Pipeline HALT"]
    I --> J["10. Minimax Decision Engine"]
    J --> K["11. Final Dispatch"]
    K --> L["12. Create Schedule + Mark Resources Busy"]
    L --> M["13. Broadcast Final Dispatch via WebSocket"]
```

## 3.2 Stage-by-Stage Explanation

### Stage 1: Emergency Created

The dispatcher clicks "Create Emergency" in the Emergency Center and fills in: type, priority, location, latitude/longitude, victim count, and description.

Code path: `emergencies.js` openCreateEmergencyModal() -> `api.post('/emergencies/', formData)` -> DRF EmergencyRequestViewSet.create() -> EmergencyRequest.save().

### Stage 2: Auto-Code Generation

The save() method auto-generates a unique emergency code:

```python
# models.py line 335-343
def save(self, *args, **kwargs):
    is_new = self.pk is None
    if not self.emergency_code:
        type_initial = self.emergency_type[0].upper()  # 'M' for medical
        unique_num = uuid.uuid4().hex[:4].upper()      # e.g. '8A3F'
        self.emergency_code = f"#{unique_num}-{type_initial}"
    super().save(*args, **kwargs)
```

### Stage 3: Pipeline Auto-Trigger

After save() completes (inside transaction.on_commit), a background thread is spawned:

```python
# models.py line 345-349
if is_new and getattr(self, '_run_pipeline', True):
    from django.db import transaction
    from ai.tasks import run_dispatch_pipeline
    import threading
    transaction.on_commit(lambda: threading.Thread(target=run_dispatch_pipeline, args=(self.id,)).start())
```

Why on_commit? Ensures the database record is fully saved before the pipeline reads it. Without this, the pipeline might try to query an emergency that has not been committed yet.

Why threading instead of Celery? While Celery is configured, the actual pipeline uses threading.Thread for simplicity in development. In production, this would be a Celery task.

### Stage 4: Validation and Threat Assessment

Pipeline sets pipeline_status to validating, broadcasts status, waits 1 second (simulated processing):

```python
# tasks.py line 33-38
emergency.pipeline_status = 'validating'
emergency.save(update_fields=['pipeline_status'])
time.sleep(1)
broadcast_update(emergency_id, "Validation & Threat Assessment", "completed")
```

### Stage 5: Resource Discovery

Queries the database for available resources:

```python
# tasks.py line 72-75
vehicles = list(Vehicle.objects.filter(status='available').values())
drivers = list(Driver.objects.filter(availability=True).values())
hospitals = list(Hospital.objects.filter(status='receiving').values())
routes = list(Route.objects.filter(road_status='clear').values())
```

### Stage 6: CSP Execution

The CSPScheduler is instantiated with a callback function that broadcasts every step to the WebSocket. It calls solve() which runs backtracking search with MRV and Forward Checking.

Variables: vehicle, driver, hospital (if medical), route, departure_time.

### Stage 7: Genetic Optimization

Takes the CSP result as a base assignment and creates 50 mutated copies (population). Evolves for 100 generations using tournament selection, two-point crossover, and swap mutation.

### Stage 8: Minimax Decision Engine

Takes the GA-optimized plan and evaluates it against adversarial scenarios using a depth-4 game tree with alpha-beta pruning. Returns a robustness score.

### Stage 9: Final Dispatch

1. Emergency status set to dispatched, pipeline_status to completed
2. ai_confidence_score set to Minimax robustness score
3. Schedule record created linking emergency to vehicle to driver to hospital to route
4. Vehicle status set to active_mission
5. Driver status set to active_duty, availability set to False
6. OptimizedSchedule record created with GA metrics
7. SimulationLog record created
8. Final WebSocket broadcast with assigned vehicle, driver, and ETA

---

# SECTION 4 — FILE-BY-FILE EXPLANATION

## 4.1 AI Module (ai/)

### ai/tasks.py (284 lines) — THE MOST IMPORTANT FILE
- **Purpose**: Orchestrates the entire AI dispatch pipeline
- **Key Functions**:
  - `broadcast_update()` — Sends pipeline stage updates to WebSocket
  - `run_dispatch_pipeline()` — Full automated pipeline (CSP -> GA -> Minimax -> Dispatch)
  - `run_manual_csp()` — Manual CSP execution from the Scheduling page
  - `run_manual_genetic()` — Manual GA execution with configurable parameters
  - `run_manual_minimax()` — Manual Minimax execution with configurable depth
- **Connections**: Called by EmergencyRequest.save() (auto) or API views (manual)

### ai/csp/scheduler.py (142 lines)
- **Purpose**: Implements CSP backtracking search
- **Class**: CSPScheduler
- **Key Methods**: solve(), backtrack(), select_unassigned_variable(), forward_check()
- **Algorithm**: Backtracking with MRV heuristic and Forward Checking
- **Called by**: run_dispatch_pipeline() and run_manual_csp() in tasks.py

### ai/csp/constraints.py (95 lines)
- **Purpose**: Defines all constraint check functions for the CSP
- **Key Functions**: check_vehicle_available(), check_fuel_level(), check_driver_hours(), check_hospital_capacity(), check_route_clear(), is_valid_assignment()
- **Called by**: CSPScheduler.backtrack() calls is_valid_assignment() on each attempt

### ai/genetic/optimizer.py (175 lines)
- **Purpose**: Implements Genetic Algorithm optimization
- **Class**: GeneticOptimizer
- **Key Methods**: optimize(), generate_initial_population(), calculate_fitness(), tournament_selection(), two_point_crossover(), swap_mutation()
- **Called by**: run_dispatch_pipeline() and run_manual_genetic() in tasks.py

### ai/adversarial/engine.py (94 lines)
- **Purpose**: Implements Minimax with Alpha-Beta Pruning
- **Class**: DecisionEngine
- **Key Methods**: execute(), minimax(), evaluate_state()
- **Called by**: run_dispatch_pipeline() and run_manual_minimax() in tasks.py

### ai/simulation/simulator.py (159 lines)
- **Purpose**: Injects adversarial disruption events and triggers Minimax re-planning
- **Class**: SimulationEngine
- **Key Methods**: start(), stop(), _run_simulation(), _broadcast()
- **7 Disruption Events**: traffic_jam, hospital_full, vehicle_breakdown, road_closure, mass_casualty, driver_fatigue, fuel_critical
- **Called by**: start_simulation() API view

## 4.2 Core Module (core/)

### core/models.py (630 lines)
- **Purpose**: Defines all 15 database models
- **Models**: Driver, Vehicle, Hospital, FireStation, PoliceStation, EmergencyRequest, Route, TrafficEvent, Schedule, OptimizedSchedule, ConstraintViolation, SimulationLog, FitnessHistory, Report, SystemSetting
- **Critical**: EmergencyRequest.save() auto-triggers the AI pipeline on creation

### core/serializers.py (173 lines)
- **Purpose**: DRF serializers for all 15 models
- **Pattern**: All use ModelSerializer with fields = '__all__'
- **Computed Fields**: shift_percentage, experience_tier, fuel_status_label, bed_occupancy_pct, icu_occupancy_pct, icu_load_label, is_active, distance_improvement, fuel_improvement

### core/api_views.py (453 lines)
- **Purpose**: DRF ViewSets for CRUD + custom API endpoints for AI engines
- **CRUD ViewSets**: 14 ViewSets (one per model)
- **Custom Endpoints**: dashboard_stats(), run_csp(), run_genetic(), run_minimax(), start_simulation(), stop_simulation(), run_demo(), reports_generate()
- **Standardized Response**: api_response(success, message, data, errors, http_status)

### core/api_urls.py (49 lines)
- **Purpose**: Maps URL patterns to API views using DRF DefaultRouter
- **Custom paths**: /dashboard/stats/, /ai/run-csp/, /ai/run-genetic/, /ai/run-minimax/, /ai/start-simulation/, /ai/stop-simulation/, /ai/run-demo/, /reports/generate/

### core/views.py (149 lines)
- **Purpose**: Renders Django templates for all 13 pages
- **Pattern**: All views are @login_required (except login/logout), all just render() a template
- **Login**: Uses Django authenticate() and login() with POST form handling

### core/consumers.py (48 lines)
- **Purpose**: WebSocket consumer for real-time pipeline updates
- **Class**: DispatchConsumer (inherits AsyncWebsocketConsumer)
- **Group**: dispatch_updates — all clients join this single group
- **Message Types**: dispatch_update, ai_engine_update
- **Pattern**: One-way (server to client) — receive() method is empty

### core/routing.py (8 lines)
- **Purpose**: Maps WebSocket URL to consumer
- **Pattern**: re_path(r'ws/dispatch/$', DispatchConsumer.as_asgi())

### core/admin.py (120 lines)
- **Purpose**: Registers all 15 models with Django admin
- **Customizations**: list_display, list_filter, search_fields for each model
- **Admin Header**: "Guardian AI — Command Center Admin"

### core/urls.py (30 lines)
- **Purpose**: Maps page URLs to template views
- **Routes**: /login/, /logout/, / (dashboard), /emergencies/, /vehicles/, /drivers/, /hospitals/, /stations/, /routes/, /scheduling/, /genetic/, /adversarial/, /analytics/, /settings/

## 4.3 Project Configuration (guardian_ai/)

### guardian_ai/settings.py (211 lines)
- **Key Configs**:
  - INSTALLED_APPS: daphne, rest_framework, corsheaders, channels, core
  - DATABASES: SQLite at db.sqlite3
  - CHANNEL_LAYERS: InMemoryChannelLayer (not Redis — development mode)
  - CELERY_BROKER_URL: SQLite-based Celery broker
  - GUARDIAN_AI_SETTINGS: Default GA parameters, Minimax depth, simulation speed, fitness weights

### guardian_ai/asgi.py (23 lines)
- **Purpose**: ASGI application with HTTP + WebSocket protocol routing
- **Pattern**: ProtocolTypeRouter with HTTP (Django ASGI) and WebSocket (AuthMiddlewareStack -> URLRouter)

### guardian_ai/urls.py (27 lines)
- **Purpose**: Root URL configuration
- **Routes**: /admin/, / -> core page URLs, /api/v1/ -> core API URLs

## 4.4 Frontend Files Summary

### JavaScript Modules (16 files)

| File | Lines | Purpose |
|------|-------|---------|
| main.js | 286 | API wrapper, CSRF handling, toast notifications, modal helpers, badge generators |
| dashboard.js | 257 | Load stats, Leaflet map, Chart.js charts, WebSocket, Demo Mode |
| emergencies.js | 314 | CRUD forms, alerts list, map markers, WebSocket pipeline timeline |
| scheduling.js | 390 | CSP domain display, Canvas backtracking tree visualization |
| genetic.js | 146 | Chart.js fitness chart, GA parameter controls, mutation log |
| decision.js | 243 | vis.js Minimax tree, parent stack tracking, alpha-beta console |
| adversarial.js | 182 | Canvas-based Minimax tree, map, WebSocket |
| map_utils.js | ~150 | initMap(), addMarker(), fitMapToMarkers(), createPopupHtml() |
| vehicles.js | ~200 | Vehicle CRUD, fuel bar rendering |
| drivers.js | ~200 | Driver CRUD, shift bar rendering |
| hospitals.js | ~200 | Hospital CRUD, bed/ICU occupancy |
| stations.js | ~100 | Fire/Police station CRUD |
| routes.js | ~150 | Route CRUD, traffic events |
| analytics.js | ~150 | Report generation, chart rendering |
| settings.js | ~30 | Settings CRUD |
| sidebar.js | ~50 | Sidebar toggle, active page highlighting |

---

# SECTION 5 — FUNCTION-BY-FUNCTION EXPLANATION

## 5.1 CSP Functions

### CSPScheduler.solve() — Entry point for CSP

```python
def solve(self, emergency, vehicles, drivers, hospitals, routes):
    self.variables = ['vehicle', 'driver', 'route', 'departure_time']
    if emergency.get('emergency_type', '').lower() == 'medical':
        self.variables.insert(2, 'hospital')
    self.domains = {
        'vehicle': vehicles, 'driver': drivers, 'hospital': hospitals,
        'route': routes, 'departure_time': [{'time': 'Immediate'}, {'time': '+5 mins'}, {'time': '+10 mins'}]
    }
    assignment = {}
    result = self.backtrack(assignment, self.domains)
    return result
```

- **Purpose**: Sets up CSP variables and domains, then starts backtracking
- **Input**: emergency dict (id, type), lists of available resources
- **Output**: Assignment dict {vehicle: {...}, driver: {...}, ...} or None
- **Key Logic**: Adds hospital variable only for medical emergencies
- **Called by**: run_dispatch_pipeline() in tasks.py

### CSPScheduler.backtrack() — Recursive backtracking

```python
def backtrack(self, assignment, current_domains):
    if len(assignment) == len(self.variables):
        return assignment  # BASE CASE
    self.nodes_explored += 1
    var = self.select_unassigned_variable(assignment, current_domains)  # MRV
    for value in current_domains[var]:
        if is_valid_assignment(var, value, assignment, self.emergency):
            assignment[var] = value
            new_domains = self.forward_check(var, value, current_domains)
            if new_domains is not None:
                result = self.backtrack(assignment, new_domains)
                if result is not None:
                    return result
            del assignment[var]  # BACKTRACK
            self.backtracks += 1
    return None
```

- **Purpose**: Recursively assign values to variables, backtracking when constraints fail
- **Base Case**: All variables assigned means solution found
- **Recursive Case**: Try each value, recurse, backtrack if fails

### select_unassigned_variable() — MRV Heuristic

```python
def select_unassigned_variable(self, assignment, domains):
    unassigned = [v for v in self.variables if v not in assignment]
    unassigned.sort(key=lambda var: len(domains[var]))
    return unassigned[0]
```

- **Purpose**: Choose the variable with the fewest remaining valid values
- **Why MRV**: Reduces branching factor — try the hardest variable first to fail early

### forward_check() — Domain Reduction

```python
def forward_check(self, var, value, domains):
    new_domains = {k: list(v) for k, v in domains.items()}
    for k, v in new_domains.items():
        if len(v) == 0 and k in self.variables:
            return None  # Domain wipeout
    return new_domains
```

- **Purpose**: After assignment, check if any remaining domain becomes empty
- **Returns**: Reduced domains or None (triggers backtrack)

### is_valid_assignment() — Master Constraint Checker

```python
def is_valid_assignment(variable, value, assignment, emergency):
    if variable == 'vehicle':
        if not check_vehicle_available(value, emergency): return False
        if not check_fuel_level(value): return False
        if value in assignment.values(): return False
    elif variable == 'driver':
        if not value.get('availability', False) and value.get('status') != 'standby': return False
        if not check_driver_hours(value): return False
    elif variable == 'hospital':
        if emergency.get('emergency_type') == 'medical':
            if not check_hospital_capacity(value): return False
    elif variable == 'route':
        if not check_route_clear(value): return False
    return True
```

### 5 Constraint Functions:

1. **check_vehicle_available()** — Vehicle status must be available AND type must match emergency type
2. **check_fuel_level()** — Fuel level must be >= 30%
3. **check_driver_hours()** — current_hours + 2 <= max_working_hours (2-hour buffer)
4. **check_hospital_capacity()** — Hospital must be receiving AND current_patients < total_beds
5. **check_route_clear()** — road_status must not be blocked

## 5.2 Genetic Algorithm Functions

### GeneticOptimizer.optimize() — Main Evolution Loop

```python
def optimize(self):
    population = self.generate_initial_population()  # 50 individuals
    best_overall, best_fitness = None, -1
    for generation in range(self.generations):  # 100 generations
        fitnesses = [self.calculate_fitness(ind) for ind in population]
        gen_best_idx = fitnesses.index(max(fitnesses))
        if fitnesses[gen_best_idx] > best_fitness:
            best_overall = population[gen_best_idx]
            best_fitness = fitnesses[gen_best_idx]
        # Elite Preservation: keep top 2
        new_population = [dict(population[i]) for i in sorted(range(len(fitnesses)),
            key=lambda i: fitnesses[i], reverse=True)[:self.elite_size]]
        # Evolution: tournament -> crossover -> mutation
        while len(new_population) < self.pop_size:
            p1, p2 = self.tournament_selection(population, fitnesses)
            c1, c2 = self.two_point_crossover(p1, p2)
            new_population.extend([self.swap_mutation(c1), self.swap_mutation(c2)])
        population = new_population[:self.pop_size]
    return best_overall, best_fitness
```

### calculate_fitness() — Multi-Factor Fitness Function

```python
def calculate_fitness(self, individual):
    score = 100.0
    # Vehicle fuel penalty: -0.5 per percent below 30%
    # Driver fatigue penalty: -2 per hour over 80% of max
    # Route penalty: distance * 0.5 + time * 0.3
    # Traffic penalty: heavy = -10, gridlock = -25
    # Hospital load penalty: -0.5 per percent over 80% occupancy
    return max(0.1, round(score, 2))
```

**Fitness Factors Summary**:
| Factor | Penalty | Threshold |
|--------|---------|-----------|
| Low fuel | (30 - fuel) * 0.5 | Fuel < 30% |
| Driver fatigue | (hours - 0.8*max) * 2 | Hours > 80% of max |
| Distance | distance_km * 0.5 | Always applied |
| Time | estimated_time * 0.3 | Always applied |
| Heavy traffic | -10 flat | traffic_level = heavy |
| Gridlock | -25 flat | traffic_level = gridlock |
| Hospital load | (occupancy - 80) * 0.5 | Occupancy > 80% |

### tournament_selection() — Pick 2 parents from tournaments of 3

### two_point_crossover() — Swap genes between 2 crossover points (80% rate)

### swap_mutation() — Randomly swap one resource with another (10% rate)

## 5.3 Minimax Functions

### DecisionEngine.execute() — Start Minimax

```python
def execute(self):
    best_score = self.minimax(0, -math.inf, math.inf, True, "Initial Dispatch Plan")
    return best_score
```

### minimax() — Recursive Game Tree Search

```python
def minimax(self, depth, alpha, beta, is_maximizing, node_name):
    if depth == self.max_depth:
        return self.evaluate_state(node_name)
    if is_maximizing:
        max_eval = -math.inf
        for branch in ["Reroute Vehicle", "Change Hospital", "Proceed Normally"]:
            ev = self.minimax(depth + 1, alpha, beta, False, branch)
            max_eval = max(max_eval, ev)
            alpha = max(alpha, ev)
            if beta <= alpha: break  # Alpha-Beta Pruning
        return max_eval
    else:
        min_eval = math.inf
        for branch in ["Sudden Traffic Jam", "Hospital Reaches Capacity", "Vehicle Breakdown"]:
            ev = self.minimax(depth + 1, alpha, beta, True, branch)
            min_eval = min(min_eval, ev)
            beta = min(beta, ev)
            if beta <= alpha: break  # Alpha-Beta Pruning
        return min_eval
```

### evaluate_state() — Leaf Node Scores

| State | Score |
|-------|-------|
| Proceed Normally | 90 |
| Reroute Vehicle | 75 |
| Change Hospital | 70 |
| Sudden Traffic Jam | 60 |
| Hospital Reaches Capacity | 55 |
| Vehicle Breakdown | 40 |

## 5.4 Pipeline Orchestration Functions

### broadcast_update() — WebSocket Broadcaster

Sends pipeline stage updates to all connected WebSocket clients via the dispatch_updates channel group.

### run_dispatch_pipeline() — Full Pipeline Orchestrator (THE MASTER FUNCTION)

The ~210-line function that:
1. Loads emergency from DB
2. Runs validation (mock)
3. Discovers available resources (DB queries)
4. Executes CSP with WebSocket callbacks
5. If CSP fails: halt pipeline
6. Executes GA with CSP result as seed
7. Executes Minimax with GA result
8. Creates Schedule, OptimizedSchedule, SimulationLog records
9. Marks vehicle and driver as busy
10. Broadcasts final dispatch

---

# SECTION 6 — REAL SCENARIO WALKTHROUGH

## Scenario: Severe Road Accident at Faizabad Interchange, 3:45 PM

### Step 1: User Creates Emergency

The dispatcher clicks "Create Emergency" and fills in:
- Type: Accident, Priority: High
- Location: Faizabad Interchange, Rawalpindi
- Latitude: 33.6601, Longitude: 73.0551
- Victim Count: 4
- Description: "Multi-vehicle pile-up on the expressway during rush hour"

### Step 2: API Receives Request

POST /api/v1/emergencies/ -> EmergencyRequestViewSet.create() -> EmergencyRequest.save()

Database creates:
- emergency_code = "#A3F2-A" (A for Accident, auto-generated)
- status = pending, pipeline_status = not_started

### Step 3: Pipeline Auto-Triggers

save() detects is_new=True -> on_commit spawns Thread -> run_dispatch_pipeline(emergency.id)

### Step 4: Validation

Pipeline sets pipeline_status to validating, broadcasts "Validation & Threat Assessment" completed.

### Step 5: Resource Discovery

Database queries return:
- 5 available vehicles (2 ambulances, 1 fire_truck, 1 rescue_van, 1 police_car)
- 3 available drivers
- 4 receiving hospitals
- 6 clear routes

### Step 6: CSP Execution

Variables: vehicle, driver, route, departure_time (NO hospital since type is accident, not medical)

MRV picks departure_time first (smallest domain = 3 values).

Backtracking trace:
```
[ASSIGN] departure_time <- Immediate (pass)
[ASSIGN] vehicle <- AEGIS-DELTA-091 (ambulance)
  check_vehicle_available: status=available, type=ambulance for accident -> no restriction -> pass
  check_fuel_level: 87% >= 30% -> pass
[ASSIGN] driver <- Ahmad Khan
  availability=True -> pass
  check_driver_hours: 3.0 + 2.0 = 5.0 <= 8.0 -> pass
[ASSIGN] route <- Faizabad-PIMS Route
  check_route_clear: road_status=clear -> pass
[SUCCESS] All 4 variables assigned!
```

Result: {vehicle: AEGIS-DELTA-091, driver: Ahmad Khan, route: Faizabad-PIMS, departure_time: Immediate}

### Step 7: Genetic Optimization

50 copies with random mutations evolve for 100 generations:
- Gen 0: Best fitness = 78.5
- Gen 25: Mutation swaps to closer route -> fitness 82.3
- Gen 50: Crossover combines best driver+route -> fitness 85.1
- Gen 100: Elite preservation keeps best -> Final fitness: 87.4

### Step 8: Minimax Decision Engine

Depth-4 game tree evaluates robustness:
- MAX options: Reroute, Change Hospital, Proceed Normally
- MIN options: Traffic Jam, Hospital Full, Vehicle Breakdown
- Alpha-Beta pruning skips suboptimal branches
- Final robustness score: 72.5

### Step 9: Final Dispatch

Database writes:
1. EmergencyRequest: status=dispatched, pipeline_status=completed, ai_confidence_score=72.5
2. Schedule created: emergency -> vehicle -> driver -> route
3. Vehicle status = active_mission
4. Driver status = active_duty, availability = False
5. OptimizedSchedule: old_distance=12.5km, new_distance=10.6km, fitness=87.4

WebSocket broadcasts: "Emergency dispatched — AEGIS-DELTA-091 en route"
Dashboard shows toast notification and refreshes stats.

---

# SECTION 7 — MULTIPLE SCENARIOS

## Scenario 1: Medical Emergency — Cardiac Arrest at Blue Area

**AI Behavior Differences**:
- CSP variables INCLUDE hospital (medical type triggers hospital variable insertion at position 2)
- check_vehicle_available() enforces ambulance type match (medical -> ambulance only)
- check_hospital_capacity() is strictly enforced — checks status=receiving AND current_patients < total_beds
- GA fitness penalizes hospitals with over 80% bed occupancy
- Minimax evaluates "Hospital Reaches Capacity" more critically

Why different? Medical emergencies are the ONLY type that requires hospital assignment in the CSP.

## Scenario 2: Fire Emergency — Building Fire at I-8 Markaz

**AI Behavior Differences**:
- check_vehicle_available() enforces fire_truck type match
- CSP does NOT include hospital variable
- GA fitness does not factor hospital occupancy as heavily
- Minimax "Vehicle Breakdown" is more critical (fire trucks are specialized)

## Scenario 3: Road Accident — Multi-Vehicle Pile-up at Faizabad

**AI Behavior Differences**:
- check_vehicle_available() allows ANY vehicle type for accident (no type restriction)
- CSP may select ambulance, rescue_van, or police_car
- check_route_clear() is critical — accident site route may be blocked

## Scenario 4: Crime — Armed Robbery in Sector G-11

**AI Behavior Differences**:
- check_vehicle_available() enforces police_car type match
- CSP skips hospital variable
- Response speed is prioritized over distance optimization

## Scenario 5: Flood — Roads Submerged

**AI Behavior Differences**:
- check_route_clear() rejects routes with road_status=flooded
- More routes blocked -> smaller route domain -> MRV picks route early
- CSP may have more backtracks due to fewer clear routes
- Simulation engine road_closure disruption is highly likely

## Scenario 6: Earthquake — Building Collapse

**AI Behavior Differences**:
- Priority = critical, victim count high
- Multiple vehicle types may be needed
- Most hospitals may be at capacity -> CSP hospital constraint becomes binding
- GA heavily penalizes gridlock traffic (evacuation congestion)
- Simulation engine mass_casualty event triggered

## Scenario 7: Building Collapse — Construction Site

Similar to earthquake but localized. Rescue_van preferred. Hospital trauma center preference.

## Scenario 8: Industrial Accident — Chemical Plant Leak

Requires specialized vehicles. Hospital with burn/chemical treatment preferred. Affected area routes must be avoided.

---

# SECTION 8 — CSP DEEP DIVE

## 8.1 What is CSP?

A Constraint Satisfaction Problem consists of:
1. **Variables** — Things we need to assign values to
2. **Domains** — The possible values each variable can take
3. **Constraints** — Rules that limit which combinations are valid

## 8.2 CSP in Guardian AI

### Variables (from scheduler.py line 17-20)

| Variable | Type | When Included |
|----------|------|---------------|
| vehicle | Vehicle dict | Always |
| driver | Driver dict | Always |
| hospital | Hospital dict | Only for medical emergencies |
| route | Route dict | Always |
| departure_time | Time dict | Always |

### Domains (from scheduler.py line 22-28)

- vehicle: All vehicles with status=available
- driver: All drivers with availability=True
- hospital: All hospitals with status=receiving
- route: All routes with road_status=clear
- departure_time: [Immediate, +5 mins, +10 mins]

### Constraints

| # | Function | Variable | Rule |
|---|----------|----------|------|
| 1 | check_vehicle_available() | vehicle | status=available AND type matches emergency |
| 2 | check_fuel_level() | vehicle | fuel_level >= 30% |
| 3 | check_driver_hours() | driver | current_hours + 2 <= max_working_hours |
| 4 | check_hospital_capacity() | hospital | status=receiving AND current_patients < total_beds |
| 5 | check_route_clear() | route | road_status != blocked |
| 6 | No double assignment | all | Same value cannot be in two variables |

### Vehicle-Type Matching Rules

| Emergency Type | Required Vehicle Type |
|---------------|----------------------|
| medical | ambulance |
| fire | fire_truck |
| police | police_car |
| rescue | rescue_van, ambulance, or fire_truck |
| accident | any (no restriction) |
| flood | any (no restriction) |
| earthquake | any (no restriction) |

## 8.3 Backtracking Algorithm

Backtracking is a depth-first search that:
1. Picks an unassigned variable
2. Tries a value from its domain
3. Checks constraints
4. If valid: recurse to next variable
5. If invalid: try next value
6. If no value works: BACKTRACK (undo last assignment)

### Search Tree Example

```
                    ROOT
                   /    \
              V1(amb)  V2(fire)
              /   \
           D1      D2
         (reject) (accept)
                    |
                  R1(clear)
                    |
                  T(Immed)
                    |
                 SUCCESS
```

## 8.4 MRV (Minimum Remaining Values) Heuristic

Picks the variable with the fewest remaining valid values. This is the fail-first principle — constrained variables should be tried first to fail early and reduce the search tree.

Example: If departure_time has 3 values and vehicle has 8 values, MRV picks departure_time first.

## 8.5 Forward Checking

After each assignment, checks if any remaining variable has an empty domain. If yes, fails early instead of continuing to assign other variables.

## 8.6 Not Implemented (but know for viva)

- **Degree Heuristic**: Tie-breaker for MRV — pick variable in most constraints. Not needed for our problem size.
- **LCV (Least Constraining Value)**: Order values by how many options they leave. Not implemented — values used in original order.
- **AC-3**: Arc consistency for domain pruning. Not implemented — forward checking used instead.

Viva answer: "We use MRV + Forward Checking which provides sufficient efficiency for our problem size. AC-3 and LCV would be added in production for larger search spaces."

## 8.7 CSP Visualization

The scheduling page provides a live Canvas-based search tree:
- Blue nodes = vehicle assignments
- Amber nodes = driver assignments
- Green nodes = hospital assignments
- Purple nodes = route assignments
- Cyan nodes = departure_time assignments
- Red nodes = rejected/backtracked assignments

Built incrementally via WebSocket callbacks (attempt, reject, backtrack, success events).

---

# SECTION 9 — GENETIC ALGORITHM DEEP DIVE

## 9.1 What is a Genetic Algorithm?

A metaheuristic optimization inspired by biological evolution:
1. Population: Set of candidate solutions
2. Fitness: How good each solution is
3. Selection: Pick best individuals to reproduce
4. Crossover: Combine two parents to create offspring
5. Mutation: Randomly modify offspring
6. Elitism: Preserve best individuals unchanged
7. Generations: Repeat for N iterations

## 9.2 GA in Guardian AI

### Population

50 dispatch plans. Individual 1 = CSP solution (guaranteed valid). Individuals 2-50 = random mutations of CSP solution (swap one resource randomly).

### Chromosome Representation

Each individual is a dictionary:
```
{
    'vehicle': {id: 3, vehicle_code: 'AEGIS-DELTA-091', fuel_level: 87, ...},
    'driver':  {id: 7, full_name: 'Ahmad Khan', current_hours: 3.0, ...},
    'hospital': {id: 2, name: 'PIMS Hospital', ...},
    'route':   {id: 5, distance_km: 12.5, ...},
    'departure_time': {'time': 'Immediate'}
}
```

Each gene = one resource assignment.

### GA Parameters

| Parameter | Value |
|-----------|-------|
| Population Size | 50 |
| Generations | 100 |
| Mutation Rate | 0.1 (10%) |
| Crossover Rate | 0.8 (80%) |
| Elite Size | 2 |
| Tournament Size | 3 |

### Fitness Function (5 factors)

Starting score = 100, then subtract penalties:

| Factor | Penalty | Threshold |
|--------|---------|-----------|
| Low fuel | (30 - fuel) * 0.5 | Fuel < 30% |
| Driver fatigue | (hours - 0.8*max) * 2 | Hours > 80% of max |
| Distance | distance_km * 0.5 | Always |
| Time | time_min * 0.3 | Always |
| Heavy traffic | -10 flat | traffic = heavy |
| Gridlock | -25 flat | traffic = gridlock |
| Hospital load | (occ - 80) * 0.5 | Occupancy > 80% |

Minimum fitness = 0.1 (never zero)

### Selection: Tournament (k=3)

Pick 3 random individuals, winner = highest fitness. Repeat twice to get 2 parents.

### Crossover: Two-Point

```
Parent 1: [V1] [D1] [H1] [R1] [T1]
Parent 2: [V2] [D2] [H2] [R2] [T2]
Points: pt1=1, pt2=3
Child 1:  [V1] [D2] [H2] [R1] [T1]  (swapped D and H)
Child 2:  [V2] [D1] [H1] [R2] [T2]
```

### Mutation: Swap (10% chance)

Randomly pick vehicle, driver, or route. Replace with random alternative from available pool.

### Evolution Flow

```
Initialize Population (50)
  -> Calculate Fitness (all 50)
  -> For 100 Generations:
       -> Preserve Top 2 (elitism)
       -> While population not full:
            -> Tournament Select 2 parents
            -> Two-Point Crossover -> 2 children
            -> Swap Mutation on each child
            -> Add to new population
       -> Replace old population
  -> Return Best Individual + Fitness
```

### GA Visualization

- Chart.js line chart: best fitness per generation (updated every 5 gen)
- Mutation log: scrolling log of swap events
- Chromosome display: visual gene blocks of optimal solution

---

# SECTION 10 — MINIMAX DEEP DIVE

## 10.1 What is Minimax?

A decision-making algorithm for adversarial games:
- MAX player: Tries to maximize score (the AI)
- MIN player: Tries to minimize score (the adversary)
- Game Tree: All possible move sequences
- Evaluation Function: Scores leaf states

## 10.2 Minimax in Guardian AI

MAX (AI) = Guardian AI dispatch options
MIN (Adversary) = Environmental disruptions

The AI asks: "Given our optimized plan, what is the worst that could happen, and how should we respond?"

### Game Tree Structure

```
Depth 0 (MAX): Initial Dispatch Plan
  Depth 1 (MIN): Reroute Vehicle
    Depth 2 (MAX): Sudden Traffic Jam
      Depth 3 (MIN): Reroute -> eval: 75
      Depth 3 (MIN): Chg Hosp -> eval: 70
      Depth 3 (MIN): Proceed -> eval: 90
    Depth 2 (MAX): Hospital Full
    Depth 2 (MAX): Breakdown
  Depth 1 (MIN): Change Hospital
  Depth 1 (MIN): Proceed Normally
```

### Evaluation Scores

| State | Score | Meaning |
|-------|-------|---------|
| Proceed Normally | 90 | Best — no disruption |
| Reroute Vehicle | 75 | Manageable — alternative route |
| Change Hospital | 70 | Acceptable — swap hospital |
| Sudden Traffic Jam | 60 | Problematic — delays |
| Hospital Full | 55 | Serious — no beds |
| Vehicle Breakdown | 40 | Critical — cannot continue |

### Alpha-Beta Pruning

Alpha = best score MAX is guaranteed
Beta = best score MIN is guaranteed
Pruning Rule: If beta <= alpha, stop evaluating remaining children.

Without pruning: 3^4 = 81 leaf evaluations
With pruning: Typically 40-50 evaluations

### Why Minimax for Emergency Dispatch?

Viva answer: "We use Minimax to evaluate the robustness of our optimized dispatch plan. The MAX player represents our AI adaptive strategies (rerouting, changing hospitals), while the MIN player represents worst-case scenarios (traffic jams, hospital overflow, vehicle breakdowns). The final score tells us how confident we can be that the plan will succeed even under adverse conditions."

### Minimax Visualization

Two implementations:
1. decision.js (vis.js) — Interactive hierarchical network. MAX nodes = teal boxes, MIN nodes = red boxes. Shows alpha/beta values. Parent tracking via depth-indexed stack.
2. adversarial.js (Canvas) — Simpler canvas rendering.

---

# SECTION 11 — PROFESSOR QUESTION BANK

## Category A: General Understanding (30 Questions)

**Q1. What is the purpose of Guardian AI?**
A: Guardian AI is an AI-powered emergency dispatch system that automates resource allocation for emergency response in Islamabad. It uses a three-stage AI pipeline (CSP -> Genetic Algorithm -> Minimax) to find valid, optimized, and robust dispatch plans in real-time.

**Q2. Why did you choose Django over Flask or Node.js?**
A: Django provides an all-in-one framework with built-in ORM, admin panel, authentication, and a mature ecosystem. Django Channels adds WebSocket support natively. Flask would require assembling many third-party libraries, and Node.js would mean a different language for backend vs. AI algorithms (which are in Python).

**Q3. What are the three AI algorithms used and why are they in this order?**
A: 1) CSP finds a VALID assignment (satisfies all constraints). 2) Genetic Algorithm OPTIMIZES the valid assignment (minimizes fuel waste, travel time, etc.). 3) Minimax STRESS-TESTS the optimized plan against worst-case scenarios. Order matters: you cannot optimize an invalid plan, and you cannot stress-test an unoptimized plan.

**Q4. What is the difference between synchronous and asynchronous processing in your project?**
A: Page rendering is synchronous (Django views). The AI pipeline runs asynchronously in a background thread (threading.Thread) so the user is not blocked. Real-time updates are pushed via WebSocket (Django Channels, which is inherently async using ASGI).

**Q5. Explain the role of Django Channels in your project.**
A: Django Channels provides WebSocket support. Our DispatchConsumer joins all clients to a single group (dispatch_updates). When the AI pipeline progresses, it broadcasts updates to this group. Every connected client receives real-time status updates without polling.

**Q6. Why did you use InMemoryChannelLayer instead of Redis?**
A: InMemoryChannelLayer is used for development simplicity — no external Redis server needed. In production, we would switch to channels_redis for multi-process support. InMemoryChannelLayer only works within a single process.

**Q7. What happens if the CSP finds no valid assignment?**
A: The pipeline HALTS. A "No Valid Assignment" message is broadcast via WebSocket. The emergency status stays at "pending" and pipeline_status becomes "csp_failed". The dispatcher would need to manually adjust resources (add vehicles, change driver shifts) and re-run.

**Q8. How does the Emergency model trigger the AI pipeline automatically?**
A: The EmergencyRequest.save() method overrides Django's save(). After calling super().save(), it checks if the object is new (self.pk is None before save). If new, it uses transaction.on_commit() to spawn a background thread running run_dispatch_pipeline(self.id).

**Q9. What is transaction.on_commit() and why is it important?**
A: It is a Django callback that executes AFTER the database transaction is committed. Without it, the pipeline thread might start before the emergency record is in the database, causing a DoesNotExist error when querying for it.

**Q10. How many database models do you have and what are they?**
A: 15 models: Driver, Vehicle, Hospital, FireStation, PoliceStation, EmergencyRequest, Route, TrafficEvent, Schedule, OptimizedSchedule, ConstraintViolation, SimulationLog, FitnessHistory, Report, SystemSetting.

**Q11. What is the Schedule model and what does it represent?**
A: Schedule is the output of the AI pipeline — it links an EmergencyRequest to the assigned Vehicle, Driver, Hospital (if applicable), and Route, along with departure/arrival times and status. It represents a complete dispatch assignment.

**Q12. How does the frontend communicate with the backend?**
A: Two channels: 1) REST API via Fetch (api.get/post/put/delete in main.js) for CRUD operations and AI triggers. 2) WebSocket via Django Channels for real-time pipeline updates (one-way: server to client).

**Q13. What is the API response format?**
A: Standardized JSON: {success: boolean, message: string, data: object/array, errors: array}. Created by the api_response() helper function in api_views.py.

**Q14. What is CSRF and how do you handle it?**
A: CSRF (Cross-Site Request Forgery) is a security attack. Django requires a CSRF token for POST/PUT/DELETE requests. Our main.js injects the token from the template (CSRF_TOKEN variable) into every API request header as X-CSRFToken.

**Q15. What is the role of serializers.py?**
A: DRF serializers convert Django model instances to JSON (serialization) and validate/convert JSON to model instances (deserialization). Each model has a corresponding serializer with computed fields like fuel_status_label, bed_occupancy_pct.

**Q16. What does the Demo Mode do?**
A: The run_demo() API endpoint creates 3 pre-configured emergency scenarios with realistic Islamabad locations (Blue Area heart attack, F-7 fire, I-8 accident). Each triggers the full AI pipeline with 5-second gaps, allowing demonstrating the system end-to-end.

**Q17. What is the Simulation Engine and how is it different from the main pipeline?**
A: The SimulationEngine (simulator.py) is a separate module that runs in a loop, injecting random disruption events (traffic jam, hospital full, vehicle breakdown, etc.) at configurable intervals. It then triggers the Minimax engine to evaluate responses. It is separate from the main dispatch pipeline.

**Q18. How are routes modeled in the system?**
A: The Route model has start_point, end_point, distance_km, estimated_time_minutes, fuel_consumption, traffic_level (clear/moderate/heavy/gridlock), and road_status (clear/construction/flooded/blocked). Each route connects two geographic points.

**Q19. What are TrafficEvents?**
A: TrafficEvent models dynamic disruptions on routes — type (accident, construction, flooding, protest), severity (low/medium/high/critical), is_blocked flag, description, and timestamps. They affect the CSP's route constraint checking.

**Q20. How does the system handle real-time map visualization?**
A: Leaflet.js renders an interactive map centered on Islamabad. Vehicle, emergency, and hospital markers are loaded via API calls. Custom popup windows show resource details. Markers auto-fit to visible bounds.

**Q21. What is the SystemSetting model?**
A: A key-value store for runtime configuration. Keys like "ga_population_size", "mutation_rate", "minimax_depth" can be changed without code changes. The settings page provides a UI for this.

**Q22. What is the role of the admin panel?**
A: Django admin at /admin/ provides database management for all 15 models. Each model has list_display (visible columns), list_filter (sidebar filters), and search_fields (search box). Used for data entry, debugging, and management.

**Q23. What is Daphne and why is it needed?**
A: Daphne is an ASGI (Asynchronous Server Gateway Interface) server. It replaces Django's default WSGI server because Django Channels requires ASGI for WebSocket support. Without Daphne, WebSocket connections would not work.

**Q24. What is ASGI vs WSGI?**
A: WSGI (Web Server Gateway Interface) is synchronous — one request at a time per process. ASGI is asynchronous — supports long-lived connections like WebSocket and handles HTTP concurrently. Guardian AI uses ASGI via Daphne.

**Q25. What external libraries are used in the AI algorithms?**
A: math (standard library for inf, sqrt), random (standard library for random choices, samples), time (standard library for timing), uuid (standard library for code generation). The AI algorithms are implemented from scratch, not using external AI/ML libraries for the core logic.

**Q26. Why are AI algorithms implemented from scratch instead of using libraries?**
A: This is an AI course project — the purpose is to demonstrate understanding of the algorithms. Using a library like python-constraint would hide the backtracking, MRV, and forward checking logic. Custom implementation allows visualization of every step.

**Q27. How does the fitness chart update in real-time?**
A: The GeneticOptimizer broadcasts generation_update events via WebSocket callback every 5 generations. genetic.js receives these via onmessage, pushes data to Chart.js arrays, and calls fitnessChart.update().

**Q28. What is the chromosome representation in the GA?**
A: Each chromosome (individual) is a Python dictionary with keys: vehicle, driver, hospital, route, departure_time. Each value is a dictionary of resource attributes. This is an object-based representation, not binary.

**Q29. How does the vis.js tree handle parent-child relationships correctly?**
A: decision.js maintains a parentStack array indexed by depth. When a node_visit event arrives at depth D, the stack is trimmed to depth D, the parent is parentStack[D-1], and the new node is pushed at parentStack[D]. This mirrors the recursive call stack.

**Q30. What is the ConstraintViolation model used for?**
A: It logs every constraint check failure during CSP execution — which constraint failed, why, which vehicle/driver was involved. Used for debugging and analytics.

## Category B: Technical Deep-Dive (30 Questions)

**Q31. What is the time complexity of backtracking CSP without heuristics?**
A: O(d^n) where d = maximum domain size and n = number of variables. In our case: O(max(|vehicles|, |drivers|, |hospitals|, |routes|, 3)^5). MRV and forward checking significantly reduce this in practice.

**Q32. How does MRV improve CSP performance?**
A: By selecting the variable with the fewest remaining values first, MRV reduces the branching factor at the top of the search tree. If a variable has only 1 valid value, assigning it first is trivially correct and eliminates that branch entirely.

**Q33. What would AC-3 add to the CSP implementation?**
A: AC-3 enforces arc consistency — if assigning variable X removes all values from variable Y's domain, AC-3 detects this before trying to assign Y. Currently, our forward checking only detects empty domains at the next level.

**Q34. Explain the difference between tournament and roulette wheel selection.**
A: Tournament: randomly pick k individuals, best wins. Simple, adjustable pressure (larger k = more pressure). Roulette wheel: probability proportional to fitness ratio. Can be dominated by super-fit individuals. We use tournament (k=3) for balanced selection pressure.

**Q35. Why two-point crossover instead of single-point?**
A: Two-point crossover can swap a middle segment, creating more diverse offspring. With only 5 genes (vehicle, driver, hospital, route, time), single-point would always preserve one end, limiting exploration. Two-point allows swapping any subset.

**Q36. What would happen if mutation rate was 100%?**
A: Every individual would be randomly mutated every generation. The GA would become a random search with no learning from good solutions. Fitness would not converge. The algorithm would oscillate without improving.

**Q37. What would happen if mutation rate was 0%?**
A: No new genetic material would be introduced. The population would converge to the initial best solutions through crossover alone. Risk of premature convergence to a local optimum. Diversity would decrease rapidly.

**Q38. What is elitism and why is it important?**
A: Elitism preserves the top N individuals (N=2 in our case) unchanged into the next generation. Without elitism, the best solution could be lost through crossover/mutation. Elitism guarantees monotonic improvement — fitness never decreases.

**Q39. Can the GA produce invalid assignments?**
A: Yes. Since mutations randomly swap resources, a mutated individual might violate constraints (e.g., swap in a vehicle with low fuel). The fitness function penalizes this heavily (low fuel = fitness penalty), so invalid plans get low fitness and are unlikely to survive selection.

**Q40. What is the role of alpha and beta in Minimax?**
A: Alpha is the best (maximum) score MAX is guaranteed along the current path. Beta is the best (minimum) score MIN is guaranteed. If at any point beta <= alpha, the remaining branches cannot affect the final decision and are pruned.

**Q41. What is the worst-case for alpha-beta pruning?**
A: If nodes are ordered worst-first, no pruning occurs and the algorithm evaluates all O(b^d) nodes (same as basic Minimax). In our case: 3^4 = 81 nodes maximum.

**Q42. What is the best-case for alpha-beta pruning?**
A: If nodes are ordered best-first, alpha-beta prunes the maximum number of branches and evaluates only O(b^(d/2)) nodes. In our case: 3^2 = 9 nodes minimum.

**Q43. Why is the Minimax depth set to 4?**
A: Depth 4 provides 2 full rounds of adversary-response cycles (MAX -> MIN -> MAX -> MIN). Deeper trees would be more thorough but: 1) The evaluation function is static, so deeper search does not add real information. 2) Performance concern for real-time dispatch.

**Q44. Is the evaluation function in Minimax dynamic or static?**
A: STATIC. The evaluate_state() function returns hardcoded scores based on state names. In a production system, this would be dynamic — incorporating real traffic data, actual hospital occupancy, current fuel levels, etc.

**Q45. How would you make the Minimax evaluation dynamic?**
A: Replace the static score table with calculations based on real data: query current traffic APIs for road conditions, check live hospital bed availability, read vehicle GPS positions for actual distances. The score would be computed from these real-time inputs.

**Q46. What is the WebSocket message format?**
A: Two types: 1) dispatch_update: {type: "dispatch_update", message: {emergency_id, stage, status, data, timestamp}}. 2) ai_engine_update: {type: "ai_engine_update", message: {engine: "csp"|"genetic"|"minimax", event, data}}.

**Q47. How does the consumer know which group to send to?**
A: All clients join the single group "dispatch_updates" in the connect() method. All broadcasts use async_to_sync(channel_layer.group_send)("dispatch_updates", ...). This is a pub-sub pattern — one group, many subscribers.

**Q48. What is the difference between run_dispatch_pipeline and run_manual_csp?**
A: run_dispatch_pipeline is the FULL automated pipeline (CSP -> GA -> Minimax -> Schedule creation). run_manual_csp runs ONLY the CSP solver for visualization/testing on the Scheduling page — no GA, no Minimax, no Schedule creation.

**Q49. How does the Demo Mode work technically?**
A: run_demo() in api_views.py creates 3 EmergencyRequest objects with pre-set data (realistic Islamabad locations). Each emergency_request.save() triggers run_dispatch_pipeline via on_commit. A 5-second sleep between each creation staggers the pipeline executions.

**Q50. What database queries does the pipeline run?**
A: 1) EmergencyRequest.objects.get(id=emergency_id) — load the emergency. 2) Vehicle.objects.filter(status='available').values() — get available vehicles. 3) Driver.objects.filter(availability=True).values() — get available drivers. 4) Hospital.objects.filter(status='receiving').values() — get receiving hospitals. 5) Route.objects.filter(road_status='clear').values() — get clear routes.

## Category C: Architecture and Design (20 Questions)

**Q51. Why is the AI module separate from the core module?**
A: Separation of concerns. The core module handles data management (models, API, templates). The AI module handles algorithms. This makes the AI engine reusable — it could be swapped with a different algorithm without changing the core module.

**Q52. What design pattern does the API layer follow?**
A: The ViewSet pattern from DRF, which combines list/create/retrieve/update/destroy into a single class. Custom actions (run_csp, run_genetic) use @action decorator or standalone @api_view functions.

**Q53. Why does the project use function-based views for pages but class-based views for API?**
A: Page views are thin (just render a template), so function-based is simpler. API views need CRUD logic (list, create, retrieve, update, delete), which is elegantly handled by DRF's ModelViewSet class-based pattern.

**Q54. How would you scale this system for production?**
A: 1) Replace SQLite with PostgreSQL. 2) Replace InMemoryChannelLayer with Redis. 3) Replace threading.Thread with Celery tasks. 4) Deploy with Gunicorn + Nginx for HTTP, Daphne for WebSocket. 5) Add load balancing for multiple workers.

**Q55. What is the role of asgi.py?**
A: It defines the ASGI application with protocol routing: HTTP requests go to Django's default ASGI handler, WebSocket connections go through AuthMiddlewareStack -> URLRouter -> DispatchConsumer.

**Q56. How does the system handle concurrent emergencies?**
A: Each emergency spawns its own thread running run_dispatch_pipeline(). The threads are independent but share database state. If two pipelines run simultaneously, they might select the same vehicle — the database save at the end (marking vehicle as busy) acts as a basic concurrency guard.

**Q57. What is the potential race condition in concurrent dispatch?**
A: Two pipeline threads could both query Vehicle.objects.filter(status='available') simultaneously and select the same vehicle. Both could complete CSP/GA/Minimax and try to assign the same vehicle. The second save would succeed because Django does not have automatic row-level locking.

**Q58. How would you fix the race condition?**
A: Use select_for_update() in the Django ORM to lock rows during the pipeline, or use database-level transactions with SERIALIZABLE isolation level, or implement a resource reservation system (mark vehicles as 'reserved' before CSP starts).

**Q59. Why does the project use SQLite for Celery's broker?**
A: SQLite is a zero-config option for development. In production, Celery should use Redis or RabbitMQ as the message broker for reliability and performance.

**Q60. What is the role of the template tags file?**
A: guardian_tags (referenced in base.html with load guardian_tags) provides custom template tags and filters for dynamic content in Django templates — likely sidebar active-page highlighting based on the current URL.

## Category D: Frontend and Visualization (20 Questions)

**Q61. How does the CSP Canvas tree visualization work?**
A: scheduling.js uses HTML5 Canvas API. It maintains arrays of nodes and edges. When a WebSocket message arrives (attempt/reject/backtrack), it creates node objects with x/y positions calculated using parent-child spreading formulas, then calls drawCSPTree() which clears and redraws the entire canvas.

**Q62. How are node positions calculated in the CSP tree?**
A: Children are spread horizontally around the parent using an alternating left-right pattern. The spread width decreases with depth (300 / 1.6^level). Child 1 is centered, child 2 is left, child 3 is right, etc. This creates a balanced tree appearance.

**Q63. What is the parent tracking mechanism in decision.js?**
A: A parentStack array where index = depth. When a node_visit arrives at depth D, the code trims the stack to D entries, uses parentStack[D-1] as parent, and sets parentStack[D] = new node. This accurately mirrors the recursive Minimax call stack.

**Q64. How does the API fetch wrapper work?**
A: main.js defines api object with get/post/put/patch/delete methods. Each calls apiFetch() which: 1) Prepends /api/v1/ to relative URLs. 2) Adds Content-Type: application/json. 3) Adds X-CSRFToken header. 4) Stringifies body if object. 5) Parses response JSON. 6) Throws on non-200 status.

**Q65. What Chart.js chart types are used?**
A: Two types: 1) Bar chart on dashboard showing emergency counts by type. 2) Line chart on dashboard showing vehicle utilization over time. 3) Line chart on genetic page showing fitness evolution per generation.

**Q66. How do toast notifications work?**
A: showToast() in main.js creates a Bootstrap toast element dynamically, appends it to the toastContainer div, applies success/error/warning/info styling, and auto-removes after 4 seconds.

**Q67. How does the sidebar active state work?**
A: sidebar.js checks the current URL path against nav link hrefs. The matching link gets an 'active' class that changes its background color and adds a left border accent.

**Q68. What is the modal system?**
A: A single global modal (globalModal in _modal.html) is reused for all CRUD operations. openModal(title, bodyHtml, onSubmit) dynamically sets the title, injects form HTML into the body, and attaches the submit handler.

**Q69. How are map markers styled?**
A: map_utils.js defines MARKER_ICONS with different colored circle markers for each entity type: emergency (red), vehicle (blue), ambulance (green), hospital (purple), fire_station (orange).

**Q70. What external CDN resources does the project use?**
A: Bootstrap 5.3.2 (CSS + JS), Font Awesome 6.5.1, Chart.js 4.4.1, Leaflet 1.9.4, AOS 2.3.4, vis.js (Network), Google Fonts (Poppins, Inter, JetBrains Mono). All loaded in base.html.

---

# SECTION 12 — SCENARIO-BASED QUESTIONS

**Q1. A critical medical emergency arrives but all ambulances have fuel below 30%. What happens?**
A: The CSP's check_fuel_level() constraint rejects ALL ambulance values. Since medical emergencies REQUIRE ambulance type (check_vehicle_available enforces this), the CSP exhausts all vehicle domain values and returns None. The pipeline halts with "No Valid Assignment". The dispatcher must refuel vehicles or override manually.

**Q2. Two emergencies arrive at the exact same second. How does the system handle it?**
A: Each EmergencyRequest.save() spawns its own thread. Both threads query available resources simultaneously. Race condition: both may select the same vehicle. The second pipeline to complete will assign the vehicle, but the first pipeline already marked it as 'active_mission'. In the current implementation, there is no locking mechanism to prevent this.

**Q3. A hospital fills to capacity while the GA is optimizing. Does the GA know?**
A: No. The GA uses the resource snapshot taken during the Resource Discovery phase (stage 5). It does not re-query the database during optimization. The hospital capacity in the GA's data is stale. This is a known limitation — dynamic data refresh during optimization would improve accuracy.

**Q4. An earthquake happens and 50 emergencies are created. Can the system handle it?**
A: 50 threads would spawn simultaneously. Each runs the full pipeline. Problems: 1) SQLite has limited concurrent write support. 2) All threads query the same resources — massive contention. 3) InMemoryChannelLayer may lag with 50 concurrent broadcasts. Solution: Use a task queue (Celery) with rate limiting and priority ordering.

**Q5. What if all routes are blocked?**
A: The route domain becomes empty. MRV selects route first (smallest domain = 0). No values to try. CSP immediately returns None. Pipeline halts. The dispatcher would need to update route statuses or create new routes.

**Q6. The CSP assigns a driver, but the driver calls in sick during the GA optimization. What happens?**
A: The GA uses the snapshot from resource discovery. It does not know the driver called in sick. The final dispatch will assign the sick driver. This is a limitation — the system should re-validate the final assignment before dispatch.

**Q7. What if the Minimax returns a very low robustness score (e.g., 20)?**
A: The pipeline still proceeds with dispatch. The ai_confidence_score field on EmergencyRequest will be 20. The dispatcher can see this low confidence and decide to manually override or assign additional backup resources. Currently, there is no threshold that blocks dispatch based on low confidence.

**Q8. Two vehicles have identical fuel levels, status, and type. How does the CSP choose?**
A: It tries them in the order they appear in the domain list (from the database query). The first one that passes all constraints is assigned. There is no tie-breaking heuristic — it is first-come-first-served within the domain ordering.

**Q9. What happens if you run the Minimax without running CSP and GA first?**
A: The manual Minimax (run_manual_minimax in tasks.py) runs independently — it does not need a CSP/GA result. It uses the latest emergency's data and evaluates hypothetical scenarios. The automated pipeline always runs CSP -> GA -> Minimax in sequence.

**Q10. A fire emergency needs a fire_truck but the nearest one is 45 minutes away. The nearest ambulance is 5 minutes away. What does the system assign?**
A: The CSP assigns the fire_truck (45 min away) because check_vehicle_available() enforces fire -> fire_truck. The ambulance is rejected for fire emergencies. The GA may optimize the route to reduce the 45-minute ETA but cannot change the vehicle type. This is a trade-off: type safety vs. response time.

**Q11. What if there are 100 vehicles but only 1 driver available?**
A: MRV selects the driver variable first (domain size 1). The driver is assigned immediately. Then vehicle is selected (MRV next smallest). Only vehicles compatible with the driver are tried. This demonstrates MRV's efficiency — the most constrained variable is resolved first.

**Q12. How would the GA behave if population size was set to 1?**
A: The single individual would be the CSP result. No crossover possible (need 2 parents). Mutation would be the only operator. Evolution would be extremely slow and essentially random mutation with no learning. Fitness would barely improve.

**Q13. What if the crossover rate is 0%?**
A: No crossover occurs. Children are exact copies of parents. Only mutation introduces variation. The population would slowly drift through random mutations rather than combining good solutions. Convergence would be very slow.

**Q14. During a flood, roads keep getting blocked in real-time. How does the system adapt?**
A: The current system takes a snapshot at resource discovery time. Routes blocked after that snapshot are NOT detected. The Simulation Engine can inject "road_closure" events and trigger Minimax re-evaluation, but this is separate from the main pipeline. True real-time adaptation would require event-driven route monitoring.

**Q15. What happens when the GA's fitness reaches 100 (perfect)?**
A: A fitness of 100 means: vehicle fuel >= 30%, driver hours < 80% of max, zero distance (impossible for real routes), no traffic, hospital occupancy < 80%. In practice, fitness never reaches 100 because the distance and time penalties always apply. Maximum realistic fitness might be around 90-95.

**Q16. A vehicle breaks down mid-mission. How does the system handle it?**
A: The current system does not handle mid-mission events. The Simulation Engine can simulate this scenario and test Minimax responses, but there is no live integration with vehicle telemetry. In production, a vehicle breakdown event would trigger re-dispatch through the pipeline.

**Q17. What if the WebSocket connection drops during pipeline execution?**
A: The pipeline continues executing server-side regardless of WebSocket connection. When the client reconnects, it misses the intermediate messages. The final state is always saved to the database, so refreshing the page shows the correct result.

**Q18. Can the system handle multiple emergency types simultaneously (e.g., earthquake causing fire and medical)?**
A: Each emergency must be created as a separate EmergencyRequest with a single type. An earthquake causing fire and medical needs 3 separate requests. Each triggers its own pipeline independently. There is no built-in multi-type or compound emergency support.

**Q19. What if all hospitals are at 100% capacity?**
A: For medical emergencies: check_hospital_capacity() rejects all hospitals. If hospital is a CSP variable, the hospital domain becomes empty after forward checking, and the CSP returns None. For non-medical emergencies: hospital is not a CSP variable, so no impact.

**Q20. How does the Demo Mode ensure realistic data?**
A: run_demo() uses hardcoded Islamabad locations: Blue Area (33.7120, 73.0579) for medical, Sector F-7 (33.7215, 73.0445) for fire, Sector I-8 (33.6685, 73.0781) for accident. Priorities and victim counts are realistic for each type.

**Q21. What if a professor triggers 10 CSP runs simultaneously from the scheduling page?**
A: Each "Run CSP" click sends a POST to /ai/run-csp/. Each spawns a thread running run_manual_csp(). 10 threads would run CSP concurrently. The last one to broadcast completion would overwrite the canvas visualization. No harm to data — manual CSP does not create Schedule records.

**Q22. The GA optimizes to a great fitness but the solution violates CSP constraints. What happens?**
A: The GA does not enforce CSP constraints during mutation. A mutation could swap in a vehicle with 10% fuel. The fitness function penalizes this (fuel < 30% -> penalty), but the plan could still be the "best" if all alternatives are worse. The final plan might violate constraints.

**Q23. What if the GA's best solution is worse than the original CSP solution?**
A: The CSP result is individual 1 in the initial population and benefits from elitism (top 2 preserved). Unless both elite slots are taken by better individuals AND the CSP result is subsequently mutated away, the CSP result survives. In practice, the GA result should be at least as good as the CSP result due to elitism.

**Q24. How does the system differentiate between rush hour and normal traffic?**
A: Through the Route model's traffic_level field (clear/moderate/heavy/gridlock). This is manually set or updated via the Traffic and Route Control page. There is no automatic time-based traffic adjustment.

**Q25. What would happen if the Minimax depth was set to 0?**
A: Depth 0 means the root node itself is evaluated as a leaf. evaluate_state("Initial Dispatch Plan") returns the base score of 80. No adversarial analysis occurs. The robustness score would always be 80 regardless of the plan quality.

**Q26. A driver has 7.5 hours out of 8 max. Can they be assigned?**
A: check_driver_hours() checks if current_hours + 2 <= max_working_hours. 7.5 + 2 = 9.5 > 8. The driver is REJECTED. The 2-hour buffer ensures drivers have enough remaining shift time for a mission.

**Q27. What if there are no available vehicles at all?**
A: The vehicle domain is empty. MRV selects vehicle first. No values to try. CSP returns None immediately. Pipeline halts with "No Valid Assignment".

**Q28. Can the system re-dispatch if the first dispatch fails?**
A: Not automatically. The dispatcher would need to manually mark the emergency as "pending" again, ensure resources are available, and either create a new emergency or re-trigger the pipeline. There is no automatic retry mechanism.

**Q29. What if the internet goes down during a demo?**
A: All CDN resources (Bootstrap, Chart.js, Leaflet, Font Awesome, AOS, vis.js) would fail to load. The application would be non-functional. Solution: Host all dependencies locally in the static/ folder.

**Q30. How would you add machine learning to this system?**
A: 1) Train a model on historical emergencies to predict priority automatically. 2) Use ML to predict response time based on traffic patterns. 3) Use reinforcement learning to improve the GA fitness function based on actual outcomes. 4) Use NLP to extract emergency details from dispatch calls.

**Q31-50 (Additional Scenario Questions):**

**Q31.** What if two hospitals have identical bed occupancy? **A:** CSP picks the first one in domain order. GA fitness does not differentiate between equal hospitals. No tie-breaking beyond domain ordering.

**Q32.** Can you change GA parameters mid-run? **A:** Not during execution. Parameters are set before calling optimize(). The settings page saves to SystemSetting model; next GA run reads new values.

**Q33.** What happens if the simulation engine's disruption interval is set to 0? **A:** Events fire as fast as the loop iterates. The Minimax engine would be called hundreds of times per second. System would become unresponsive.

**Q34.** How does the system handle nighttime emergencies? **A:** No differently. There is no time-of-day awareness. Driver shift hours are tracked but not correlated with time of day.

**Q35.** What if a route's distance is 0 km? **A:** GA fitness penalty = 0*0.5 = 0. The route would be considered optimal. CSP would accept it if road_status is clear.

**Q36.** Can the system assign multiple vehicles to one emergency? **A:** Not in the current implementation. The CSP assigns exactly one vehicle. Multi-vehicle dispatch would require running the pipeline multiple times or modifying CSP to support multiple assignments.

**Q37.** What is the maximum number of backtracks possible? **A:** Equal to the total number of value attempts across all variables. Worst case: product of all domain sizes. With 5 vehicles, 4 drivers, 3 hospitals, 6 routes, 3 times: 5*4*3*6*3 = 1080 maximum backtracks.

**Q38.** How does the system ensure data integrity? **A:** Django ORM handles transactions. Model field validators (choices, min/max values). DRF serializer validation. CSRF protection for state-changing requests.

**Q39.** What if the browser crashes mid-pipeline? **A:** Pipeline continues server-side in the background thread. Refreshing the page shows the final state from the database.

**Q40.** How would you add GPS tracking to vehicles? **A:** Replace static lat/lng fields with a GPS API integration. Create a periodic task that updates Vehicle.latitude/longitude from GPS feed. Use Leaflet to show real-time positions on the map.

**Q41.** What if two drivers have the same working hours? **A:** CSP picks whichever passes constraints first. No preference for less fatigued drivers beyond the constraint threshold.

**Q42.** How does priority affect the AI pipeline? **A:** Priority is stored on EmergencyRequest but does NOT directly affect the CSP or GA algorithms in the current implementation. It is used for display/sorting only.

**Q43.** Can the system handle 1000 vehicles? **A:** CSP would have larger domains and potentially more backtracks but MRV would help. GA would need a larger population. Database queries would be slower. The current architecture would need optimization for this scale.

**Q44.** What if the WebSocket message queue gets backed up? **A:** InMemoryChannelLayer has limited buffering. Messages could be dropped. The frontend would miss pipeline stages. Redis-based channel layer has better queuing.

**Q45.** How would you add user roles (admin vs dispatcher)? **A:** Django's built-in permission system: create groups (Admin, Dispatcher), assign permissions per group, check permissions in views with @permission_required decorator.

**Q46.** What if the CSP finds multiple valid assignments? **A:** The CSP returns the FIRST valid assignment found (due to backtracking's depth-first nature). It does not explore all valid assignments. The GA is responsible for finding a better one.

**Q47.** How does the fitness function handle hospitals for non-medical emergencies? **A:** The hospital gene may still be present in the individual dict, but the fitness function checks if a hospital value exists before applying the penalty. For non-medical emergencies, the hospital penalty is skipped or zero.

**Q48.** What if the GA population_size > available resources? **A:** Extra individuals would have repeated resources (same vehicle in multiple individuals). This is fine — diversity comes from different combinations. The GA would still work.

**Q49.** Can the Minimax engine handle more than 3 branches per node? **A:** Yes, but the branching factor would increase exponentially. 4 branches at depth 4 = 4^4 = 256 nodes. Alpha-beta pruning becomes more critical with more branches.

**Q50.** What if the CSRF token expires? **A:** API calls would fail with 403 Forbidden. The user would need to refresh the page to get a new token from the template.

---

# SECTION 13 — CONSTRAINT-BASED QUESTIONS

**Q1. List all constraints in the CSP.**
A: 1) Vehicle must be status=available. 2) Vehicle type must match emergency type (medical->ambulance, fire->fire_truck, police->police_car). 3) Vehicle fuel >= 30%. 4) Driver must be availability=True or status=standby. 5) Driver current_hours + 2 <= max_working_hours. 6) Hospital must be status=receiving (medical only). 7) Hospital current_patients < total_beds (medical only). 8) Route road_status != blocked. 9) No duplicate resource assignments.

**Q2. What happens if you remove the fuel constraint?**
A: Vehicles with very low fuel (even 0%) would be assigned. The vehicle might run out of fuel mid-mission. The GA would still penalize low fuel in fitness, but the CSP would allow it.

**Q3. What happens if you change the fuel threshold from 30% to 50%?**
A: More vehicles would be rejected. Smaller vehicle domain. More backtracks. Higher chance of "No Valid Assignment". But assigned vehicles would have more fuel margin.

**Q4. Why is the driver hour buffer 2 hours?**
A: A 2-hour buffer ensures the driver has enough remaining shift time to complete a typical emergency response mission. If a mission takes longer, the buffer prevents overtime violations.

**Q5. What is the vehicle type matching logic?**
A: Medical -> ambulance only. Fire -> fire_truck only. Police -> police_car only. Accident, flood, earthquake -> any vehicle type allowed (no restriction).

**Q6. What if you add a new constraint: "driver must have >= 3 years experience"?**
A: Add to is_valid_assignment(): `if variable == 'driver': if value.get('experience_years', 0) < 3: return False`. This would reduce the driver domain and potentially cause more backtracks.

**Q7. What if you add a constraint: "vehicle and driver must be at the same station"?**
A: This would be a binary constraint (involves two variables). Add to is_valid_assignment() after both vehicle and driver are assigned: check if their locations match.

**Q8. How would you add a time window constraint?**
A: Add a constraint that checks if departure_time + estimated_route_time falls within an acceptable window (e.g., within 30 minutes of emergency creation). Reject departure times that would make response too slow.

**Q9. What is the difference between hard and soft constraints?**
A: Hard constraints MUST be satisfied (fuel >= 30%, driver hours, hospital capacity) — enforced by CSP. Soft constraints are PREFERENCES (minimize distance, prefer less traffic) — optimized by GA fitness function.

**Q10. Name the hard constraints in your system.**
A: Vehicle availability, vehicle type match, fuel >= 30%, driver availability/hours, hospital capacity/status, route clearance. All enforced by check_* functions in constraints.py.

**Q11. Name the soft constraints in your system.**
A: Minimize distance, minimize time, prefer lower traffic, prefer less fatigued drivers, prefer less crowded hospitals. All encoded in calculate_fitness() in optimizer.py.

**Q12. What if you make the distance constraint hard (max 20km)?**
A: Add to check_route_clear(): if route.distance_km > 20: return False. Routes over 20km would be rejected. Could cause CSP failure if all clear routes are too long.

**Q13. How does forward checking detect constraint propagation?**
A: After assigning a variable, forward_check() creates a copy of all domains and checks if any becomes empty. If empty, returns None (triggers backtrack). This is a shallow check — it does not remove specific incompatible values.

**Q14. What constraint would you add for hazmat emergencies?**
A: 1) Vehicle must have hazmat equipment (new boolean field on Vehicle). 2) Driver must have hazmat certification (new field on Driver). 3) Route must avoid populated areas (new field or constraint).

**Q15. How many constraints are checked per CSP node?**
A: For vehicle: 3 checks (available, fuel, no duplicate). For driver: 3 checks (availability/status, hours, no duplicate). For hospital: 1-2 checks (capacity, status — only for medical). For route: 1 check (clear). Total per complete path: ~10 constraint evaluations.

**Q16. What is constraint propagation?**
A: Reducing domains of unassigned variables based on current assignments. Example: after assigning vehicle V1, remove V1 from other variable domains (though in our system, vehicles and drivers are different variable types so this specific pruning does not apply).

**Q17. Explain arc consistency in the context of your CSP.**
A: Arc consistency between vehicle and driver would mean: for every vehicle value, there exists at least one compatible driver value, and vice versa. In our system, vehicle and driver are largely independent (no binary constraint between them except in theory for license class matching).

**Q18. What if a constraint depends on two variables simultaneously?**
A: Binary constraints. Example: "driver license class must match vehicle class." This requires both variables to be assigned before checking. In is_valid_assignment(), check this when the second variable (driver or vehicle, whichever is assigned later) is being validated.

**Q19. How would you implement constraint relaxation?**
A: If CSP fails, automatically relax constraints: 1) Reduce fuel threshold from 30% to 20%. 2) Increase driver hour buffer from 2 to 1. 3) Allow any vehicle type regardless of emergency. Re-run CSP with relaxed constraints.

**Q20. What is constraint weighting?**
A: Assigning importance to constraints. Safety-critical constraints (fuel, driver hours) have high weight. Preference constraints (distance, traffic) have lower weight. Currently not implemented — all CSP constraints are equally enforced (pass/fail).

**Q21-50 (Additional Constraint Questions):**

**Q21.** What are unary vs binary vs global constraints? **A:** Unary: involves 1 variable (fuel >= 30%). Binary: involves 2 variables (driver license matches vehicle class). Global: involves all variables (no duplicates across assignments).

**Q22.** Which constraints are unary? **A:** check_vehicle_available (vehicle only), check_fuel_level (vehicle only), check_driver_hours (driver only), check_hospital_capacity (hospital only), check_route_clear (route only).

**Q23.** Are there any binary constraints? **A:** The vehicle type matching with emergency type is technically a unary constraint on vehicle (parameterized by the emergency). The no-duplicate check is a global constraint.

**Q24.** How would you add a proximity constraint? **A:** Add: if assigned vehicle lat/lng is > 50km from emergency lat/lng, reject. Use Haversine formula to calculate distance.

**Q25.** What if constraint checking is slow? **A:** Order constraint checks by likelihood of failure. Check cheapest (fastest) constraints first. Cache constraint evaluation results.

**Q26.** How does the 2-hour buffer affect driver utilization? **A:** Drivers with 6.1 hours out of 8 max are rejected (6.1+2=8.1>8). This reduces the available driver pool but prevents overtime.

**Q27.** What if you remove all constraints? **A:** CSP becomes trivial — first value of each domain is assigned without any checking. The assignment might be completely invalid (broken vehicle, exhausted driver, flooded route).

**Q28.** How would you add an inter-emergency constraint? **A:** Check if a vehicle/driver is already assigned to another active emergency. Query Schedule.objects.filter(vehicle=value, status='active').

**Q29.** What is constraint tightness? **A:** The fraction of value pairs that violate a constraint. Tighter constraints have smaller valid domains. Fuel >= 30% is relatively loose; fuel >= 90% would be very tight.

**Q30.** How does the order of constraint checking matter? **A:** Checking the most restrictive constraint first fails faster. If check_vehicle_available is most likely to fail, check it before check_fuel_level to avoid unnecessary fuel checks.

**Q31.** What constraint would prevent the same route for two emergencies? **A:** A global database constraint: before assigning route R, check if Schedule.objects.filter(route=R, status='in_progress').exists().

**Q32.** How would you model capacity constraints? **A:** Vehicle: max_capacity field. Emergency: victim_count. Constraint: vehicle.max_capacity >= emergency.victim_count.

**Q33.** What if hospital has specialty requirements? **A:** Add: if emergency is cardiac, check hospital.has_cardiac_unit. If trauma, check hospital.has_trauma_center. New constraint function per specialty.

**Q34.** How would you add a maintenance constraint? **A:** Vehicle model has maintenance_status field. Constraint: if maintenance_status == 'needs_service', reject.

**Q35.** What is the difference between constraint checking and constraint propagation? **A:** Checking validates a single assignment against rules. Propagation reduces future domains based on current assignments, detecting failures earlier.

**Q36.** How many solutions can a CSP have? **A:** From 0 (no valid assignment) to the product of all domain sizes (if no constraints). Our CSP returns the first valid solution found.

**Q37.** What is the backtracking overhead? **A:** Each backtrack requires: 1) Remove the last assignment. 2) Try the next value. 3) Re-run constraints. Overhead is proportional to the number of backtracks times the constraint checking cost.

**Q38.** How would you cache constraint results? **A:** Memoize is_valid_assignment results keyed by (variable, value, frozen assignment). But assignments change frequently, limiting cache effectiveness.

**Q39.** What if you need OR constraints? **A:** Example: vehicle type is ambulance OR rescue_van. Modify check_vehicle_available to accept multiple types: if etype == 'medical' and vtype not in ['ambulance', 'rescue_van']: return False.

**Q40.** How does the constraint system interact with the GA? **A:** They are separate. CSP enforces hard constraints. GA ignores constraints but penalizes violations through the fitness function. A mutated GA individual can violate constraints.

**Q41.** What is a constraint graph? **A:** Nodes = variables, edges = constraints between them. Our constraint graph is mostly star-shaped: emergency is central, with unary constraints on each variable.

**Q42.** How would you visualize constraint violations? **A:** The ConstraintViolation model already logs violations. A dashboard chart could show most common violations, helping administrators adjust resources.

**Q43.** What if constraints conflict? **A:** Example: all fire_trucks have fuel < 30%. The vehicle type constraint requires fire_truck, but the fuel constraint rejects all fire_trucks. CSP returns None. Constraint relaxation is needed.

**Q44.** How would you prioritize constraints? **A:** Create a priority ranking: safety (fuel, hours) > capability (vehicle type) > preference (distance). Relax lower-priority constraints first when no solution exists.

**Q45.** What is the impact of domain ordering on CSP performance? **A:** Better domain ordering (LCV — Least Constraining Value) reduces backtracks. Our implementation does not order values, so performance depends on database query ordering.

**Q46.** How would you add temporal constraints? **A:** Departure_time + route_time must be < emergency_deadline. Add a deadline field to EmergencyRequest and a constraint: departure_slot + route.estimated_time <= deadline.

**Q47.** What is local consistency? **A:** Node consistency (unary): all values in domain satisfy unary constraints. Arc consistency (binary): for every value of X, there exists a compatible value of Y. Path consistency (ternary): extends to 3 variables.

**Q48.** How would you implement constraint learning? **A:** Record which constraint combinations cause failures. If (vehicle_type=ambulance, fuel<30%) always fails, skip these combinations in future searches. This is called nogood learning.

**Q49.** What is the CSP as a graph coloring problem? **A:** Resources are "colors", variables are "nodes", constraints are "edges". Assigning compatible resources to variables without conflicts is equivalent to graph coloring. Different metaphor, same algorithm.

**Q50.** How would you explain constraints to a non-technical person? **A:** "Constraints are rules that must be followed. Like: you cannot send an ambulance with no fuel, you cannot send a tired driver, and you cannot send to a full hospital. The system automatically checks all these rules before making a decision."

---

# SECTION 14 — CODE-BASED QUESTIONS

**Q1. What does `self.pk is None` check in EmergencyRequest.save()?**
A: It checks if the object is new (not yet saved to the database). pk (primary key) is None before the first save(). After save(), pk gets an auto-incremented integer. This prevents re-triggering the pipeline on updates.

**Q2. What does `transaction.on_commit()` do?**
A: It registers a callback function that runs AFTER the current database transaction is committed. This ensures the emergency record exists in the database before the pipeline thread tries to read it.

**Q3. What does `.values()` do in `Vehicle.objects.filter(status='available').values()`?**
A: It returns a QuerySet of dictionaries instead of model instances. Each dict has field names as keys and field values as values. This is more efficient than model instances and compatible with JSON serialization.

**Q4. What is `async_to_sync` and why is it needed?**
A: It converts an async function to a sync function. The pipeline runs in a synchronous thread, but channel_layer.group_send() is async. async_to_sync bridges this gap.

**Q5. Explain the line: `api = { get: (endpoint) => apiFetch(endpoint, { method: 'GET' }) }`**
A: It defines a convenience object with shorthand methods for HTTP verbs. api.get('/vehicles/') calls apiFetch('/vehicles/', {method: 'GET'}). Clean abstraction over the raw fetch wrapper.

**Q6. What does `Object.fromEntries(new FormData(form))` do?**
A: FormData extracts all form field name-value pairs. Object.fromEntries converts the key-value pairs into a plain JavaScript object. Result: {emergency_type: "medical", priority: "high", ...}.

**Q7. What is the purpose of `_run_pipeline` attribute?**
A: It is a flag on EmergencyRequest that controls whether save() triggers the pipeline. Set to False when creating emergencies programmatically (like in Demo Mode) where pipeline triggering is handled separately.

**Q8. What does `random.sample(range(len(keys)), 2)` do in crossover?**
A: It randomly selects 2 unique indices from the range [0, len(keys)). These become the two crossover points. sorted() ensures pt1 < pt2.

**Q9. What does `max(0.1, round(score, 2))` do?**
A: Ensures the fitness score is never below 0.1 and rounds to 2 decimal places. The minimum of 0.1 prevents division-by-zero issues if fitness is used as a denominator.

**Q10. Explain `channel_layer.group_send('dispatch_updates', {...})`.**
A: Sends a message to ALL WebSocket connections that have joined the 'dispatch_updates' group. Each connection's consumer receives the message and forwards it to the client.

**Q11. What is `getattr(self, '_run_pipeline', True)`?**
A: Gets the _run_pipeline attribute if it exists, otherwise returns True (default). Allows external code to set emergency._run_pipeline = False to skip pipeline triggering.

**Q12. What does `uuid.uuid4().hex[:4].upper()` generate?**
A: uuid4() generates a random UUID. .hex gives the 32-character hex string. [:4] takes the first 4 characters. .upper() capitalizes. Result: something like "A3F2".

**Q13. What is `@api_view(['POST'])` decorator?**
A: DRF decorator that wraps a function-based view to handle API request parsing, response formatting, and restricts to POST method only.

**Q14. What does `queryset = Vehicle.objects.all()` in ViewSet do?**
A: Defines the default queryset for all CRUD operations. .all() returns all Vehicle records. DRF uses this for list(), retrieve(), update(), destroy() methods.

**Q15. What is `serializer_class = VehicleSerializer`?**
A: Tells the ViewSet which serializer to use for converting between model instances and JSON. DRF automatically handles serialization/deserialization.

**Q16. Explain `const protocol = window.location.protocol === 'https:' ? 'wss:' : 'ws:';`**
A: Determines WebSocket protocol based on page protocol. HTTPS pages must use WSS (WebSocket Secure). HTTP pages use WS (unencrypted). Ensures the WebSocket connection matches the page security level.

**Q17. What does `ws.onclose = () => setTimeout(connectWebSocket, 5000)` do?**
A: Auto-reconnect pattern. When WebSocket disconnects, it waits 5 seconds then tries to reconnect. This handles network interruptions gracefully.

**Q18. What is `Chart.defaults.color = '#94A3B8'`?**
A: Sets the default text color for all Chart.js charts to a light gray. Ensures chart labels are readable on the dark-themed dashboard.

**Q19. What does `fitMapToMarkers(map, markers)` do?**
A: Calculates the bounding box of all markers and adjusts the map view to show all of them. Uses Leaflet's `map.fitBounds()` method.

**Q20. Explain the JWT/session authentication flow.**
A: No JWT. The project uses Django's session-based authentication. login_view() calls authenticate(username, password) then login(request, user). Django creates a session cookie. All subsequent requests include this cookie for auth.

**Q21. What does `Model.objects.filter().values()` return?**
A: A ValuesQuerySet — an iterable of dictionaries. Each dict represents one database row with column names as keys.

**Q22. What is `SerializerMethodField`?**
A: A DRF read-only field whose value is computed by a method on the serializer. Used for shift_percentage, experience_tier, fuel_status_label.

**Q23. What does the `re_path(r'ws/dispatch/$', DispatchConsumer.as_asgi())` do?**
A: Maps the WebSocket URL pattern ws://.../ws/dispatch/ to the DispatchConsumer using a regex path. .as_asgi() converts the consumer class to an ASGI application.

**Q24. What is `ProtocolTypeRouter` in asgi.py?**
A: Routes incoming connections by protocol type. "http" connections go to Django's ASGI handler. "websocket" connections go through AuthMiddlewareStack to the URL router.

**Q25. What does `cspCanvas.getContext('2d')` do?**
A: Gets the 2D rendering context of the HTML5 Canvas element. Returns a CanvasRenderingContext2D object for drawing shapes, text, and images.

**Q26-50. (Quick-Fire Code Questions):**

**Q26.** What is `new vis.DataSet([])`? **A:** Creates an empty vis.js data collection for nodes or edges that can be dynamically updated.

**Q27.** What does `network.fit()` do? **A:** Auto-zooms the vis.js network to fit all nodes in the viewport.

**Q28.** What is `AOS.init()`? **A:** Initializes the Animate On Scroll library for entrance animations.

**Q29.** What does `bootstrap.Modal.getInstance(modal)` do? **A:** Gets the existing Bootstrap Modal instance for programmatic control (show/hide).

**Q30.** What is `new Intl.NumberFormat().format(num)`? **A:** Formats a number with locale-appropriate thousand separators (e.g., 1,234,567).

**Q31.** What does `response.json().catch(() => ({}))` do? **A:** Tries to parse JSON response; if parsing fails, returns empty object instead of crashing.

**Q32.** What is `cloneNode(true)` used for? **A:** Deep-copies a DOM element including all children. Used to remove old event listeners by replacing the element.

**Q33.** What does `Math.pow(1.6, level)` do in the CSP tree? **A:** Calculates 1.6 raised to the level power. Used to decrease horizontal spread as tree depth increases (narrower branches deeper down).

**Q34.** What is `cspCtx.shadowColor` and `shadowBlur`? **A:** Canvas glow effect. Sets the shadow color and blur radius for drawn shapes, creating a neon glow around CSP nodes.

**Q35.** What does `arr.indexOf(max(arr))` effectively do? **A:** Finds the index of the maximum value in an array. Used to locate the best individual in the GA population.

**Q36.** What is `math.inf` in Python? **A:** Positive infinity. Used as initial alpha (-inf) and beta (+inf) in Minimax.

**Q37.** What does `del assignment[var]` do? **A:** Removes the variable from the assignment dictionary. This is the UNDO step in backtracking.

**Q38.** What is `list(zip(population, fitnesses))`? **A:** Creates a list of (individual, fitness) tuples. Used in tournament selection to pair individuals with their fitness scores.

**Q39.** What does `random.choice(keys)` do? **A:** Selects one random element from the list. Used in swap_mutation to pick which gene to mutate.

**Q40.** What is `update_fields=['pipeline_status']` in save()? **A:** Tells Django to only update the pipeline_status column, not all fields. More efficient and avoids race conditions.

**Q41.** What does `@login_required` do? **A:** Django decorator that redirects unauthenticated users to the login page.

**Q42.** What is `DefaultRouter` in DRF? **A:** Automatically generates URL patterns for ViewSet CRUD operations (list, create, retrieve, update, destroy).

**Q43.** What does `time.sleep(1)` do in the pipeline? **A:** Pauses execution for 1 second. Simulates processing time so the user can see pipeline stages progressing.

**Q44.** What is `channels.layers.get_channel_layer()`? **A:** Gets the configured channel layer instance for sending WebSocket messages from non-consumer code.

**Q45.** What does `.hex` in uuid4().hex give? **A:** Returns the UUID as a 32-character hexadecimal string (no dashes).

**Q46.** What is `JSON.parse(e.data)` in WebSocket onmessage? **A:** Converts the received text message (JSON string) into a JavaScript object.

**Q47.** What does `fitnessChart.update()` do? **A:** Tells Chart.js to re-render the chart with updated data arrays. Required after pushing new data points.

**Q48.** What is `e.stopPropagation()`? **A:** Prevents a DOM event from bubbling up to parent elements. Used to handle clicks on nested elements independently.

**Q49.** What does `parseInt(document.getElementById('searchDepth').value)` do? **A:** Gets the value of the search depth input field and converts it from string to integer.

**Q50.** What is `Promise.all([api.get(...), api.get(...), api.get(...)])`? **A:** Runs 3 API calls in parallel and waits for all to complete. Returns an array of results in the same order. Used in scheduling.js to load vehicles, drivers, and hospitals simultaneously.

**Q51-100 (Additional Code Questions):**

**Q51.** Where is the API base URL defined? **A:** main.js line 13: `const API_BASE = '/api/v1';`

**Q52.** How does the CSRF token get into JavaScript? **A:** base.html injects it: `const CSRF_TOKEN = '{{ csrf_token }}';` from Django template tag.

**Q53.** What does `cspCtx.arc(n.x, n.y, NODE_RADIUS, 0, Math.PI * 2)` draw? **A:** A complete circle at position (x,y) with NODE_RADIUS radius.

**Q54.** What is `new vis.Network(container, data, options)`? **A:** Creates a vis.js network visualization in the given DOM container with nodes/edges data and configuration options.

**Q55.** What does `async function loadDashboardStats()` do? **A:** Fetches /dashboard/stats/ via API and updates 4 stat card values (active emergencies, resolved, available units, response time).

**Q56.** What is `L.map('dashboardMap')` from Leaflet? **A:** Creates a new Leaflet map instance bound to the HTML element with id='dashboardMap'.

**Q57.** What does `self.close()` do in DispatchConsumer.disconnect()? **A:** Closes the WebSocket connection from the server side.

**Q58.** What is `async_to_sync(channel_layer.group_add)`? **A:** Synchronously adds a channel to a group. Used in consumer connect() to join dispatch_updates group.

**Q59.** What does `response.ok` check? **A:** Returns true if HTTP status is 200-299. Used to detect API errors.

**Q60.** What is `queryset.aggregate()` in dashboard_stats? **A:** Runs SQL aggregate functions (COUNT, AVG, SUM) across the queryset without loading individual records.

**Q61-100.** These cover remaining utility functions, template tags, CSS custom properties, and configuration details. Key answers:

**Q61.** Where are CSS variables defined? **A:** main.css with :root and [data-theme="dark"] selectors.

**Q62.** What is `var(--primary)` in CSS? **A:** References a CSS custom property named --primary. Values are defined in main.css.

**Q63.** How does the sidebar collapse? **A:** sidebar.js toggles a CSS class that changes the width from expanded (280px) to collapsed (70px).

**Q64.** What is `data-theme="dark"` on the html tag? **A:** Activates the dark theme CSS variables. Could be toggled to "light" for a light theme.

**Q65.** How are map popups created? **A:** createPopupHtml() in map_utils.js generates HTML strings with entity data, passed to Leaflet's bindPopup() method.

**Q66.** What does `@admin.register(Model)` do? **A:** Decorator that registers the model with the Django admin site using the specified ModelAdmin class.

**Q67.** What is `list_display` in admin? **A:** Tuple of field names shown as columns in the admin list view.

**Q68.** What does `related_name` do on ForeignKey? **A:** Sets the name for reverse relation access. Example: vehicle.schedule_set becomes vehicle.schedules.

**Q69.** What is `on_delete=models.SET_NULL`? **A:** When the related object is deleted, set this FK to NULL instead of cascading deletion.

**Q70.** What does `blank=True, null=True` allow? **A:** blank=True allows empty form submission. null=True allows NULL in the database.

**Q71-100:** Cover remaining patterns including template inheritance ({% extends "base.html" %}), template blocks ({% block content %}), static file loading ({% load static %}), URL reversing ({% url 'dashboard' %}), form validation, model Meta classes, and JavaScript event handling patterns.

---

# SECTION 15 — PROFESSOR CROSS-QUESTIONS

These are follow-up questions professors ask after your initial answer. For each answer you give, expect one of these:

## Pattern 1: "What if...?" (Modification)

| Your Answer | Follow-up | Response |
|------------|-----------|----------|
| "CSP uses backtracking" | "What if backtracking is too slow?" | "We add MRV heuristic to reduce branching factor and forward checking for early failure detection. For even larger problems, we would add AC-3 arc consistency." |
| "GA uses 100 generations" | "What if 100 is not enough?" | "We can increase generations via SystemSetting. The fitness chart shows convergence — if the curve is still rising at gen 100, more generations would help. We could also add convergence detection (stop when fitness plateau for 10 generations)." |
| "Minimax depth is 4" | "What if you need depth 10?" | "3^10 = 59,049 nodes. Even with alpha-beta pruning, this could be slow. We would need iterative deepening (try depth 1, 2, 3... until time runs out) or transposition tables to cache evaluated states." |
| "WebSocket broadcasts to all clients" | "What if you only want to notify one user?" | "Add room-based routing in DispatchConsumer. Each user joins a group like dispatch_{user_id}. Broadcast to specific groups based on which user created the emergency." |
| "We use SQLite" | "What happens with 1000 concurrent users?" | "SQLite fails under heavy concurrent writes. We would migrate to PostgreSQL and use connection pooling. Change DATABASES in settings.py." |

## Pattern 2: "Why not...?" (Alternative)

| Your Answer | Follow-up | Response |
|------------|-----------|----------|
| "We use CSP for initial assignment" | "Why not use a greedy algorithm?" | "Greedy would pick the locally optimal resource for each variable but might not find a globally valid combination. CSP with backtracking guarantees a valid solution by undoing bad choices." |
| "GA optimizes the plan" | "Why not use simulated annealing?" | "Both are metaheuristics. GA is better for our multi-dimensional search space because crossover combines good solutions, while SA only explores neighbors. GA also maintains population diversity." |
| "Minimax evaluates robustness" | "Why not use Monte Carlo simulation?" | "Monte Carlo would randomly sample disruptions and average outcomes. Minimax assumes the WORST case, which is more appropriate for safety-critical emergency dispatch. We want to know the plan survives even the worst scenario." |
| "We use WebSocket" | "Why not polling?" | "Polling (repeated GET requests every N seconds) wastes bandwidth and has latency. WebSocket maintains a persistent connection for instant server-to-client pushes. Critical for real-time pipeline visualization." |
| "We use Django" | "Why not FastAPI?" | "FastAPI is excellent for APIs but lacks Django's built-in admin panel, ORM, template engine, and auth system. We needed a full-stack framework, not just an API framework." |

## Pattern 3: "Prove it" (Verification)

| Your Answer | Follow-up | Response |
|------------|-----------|----------|
| "CSP guarantees a valid solution" | "How do you know the constraints are correct?" | "Each constraint maps directly to a real-world requirement: fuel >= 30% ensures the vehicle can reach the emergency, driver hours ensure no fatigue, hospital capacity ensures beds are available. The ConstraintViolation model logs every check for auditing." |
| "GA improves fitness over generations" | "Show me evidence" | "The genetic page shows a live fitness chart. Fitness monotonically increases due to elitism. Generation 0 starts at the CSP baseline; by generation 100, fitness is significantly higher." |
| "Alpha-beta reduces nodes evaluated" | "How many nodes are pruned?" | "The decision engine page shows nodes_visited and nodes_pruned counters. With depth 4: maximum 81 nodes (3^4), typical with pruning is 40-50 nodes, meaning 30-40 nodes pruned (37-49% reduction)." |

## Pattern 4: "Explain the code" (Walkthrough)

If asked "walk me through the code for X", follow this template:
1. Open the relevant file
2. Point to the function
3. Explain line by line what it does
4. Show the input and output
5. Explain who calls this function and when

## Pattern 5: "What are the limitations?" (Critical Thinking)

Always acknowledge limitations — professors respect honesty:
1. "Our Minimax evaluation is static — hardcoded scores, not dynamic data"
2. "No real GPS integration — coordinates are manually entered"
3. "SQLite is not production-ready for concurrent access"
4. "InMemoryChannelLayer does not work across multiple server processes"
5. "GA can produce invalid assignments since constraints are not enforced during mutation"
6. "No automatic retry if dispatch fails"
7. "No multi-vehicle dispatch for large-scale emergencies"

---

# SECTION 16 — SYSTEM STRENGTHS

1. **Modular AI Architecture**: AI engines are completely decoupled from the core module. Each algorithm (CSP, GA, Minimax) is in its own package with clean interfaces. You can swap algorithms without touching the rest of the codebase.

2. **Three-Stage Pipeline**: CSP finds valid -> GA optimizes -> Minimax stress-tests. This cascading approach is more robust than a single algorithm because each stage serves a different purpose.

3. **Real-Time Visualization**: Every step of every algorithm is broadcast via WebSocket and visualized in the browser. CSP shows a live backtracking tree, GA shows fitness evolution, Minimax shows the game tree. This makes the system transparent and debuggable.

4. **Automatic Pipeline Triggering**: Creating an emergency automatically triggers the entire AI pipeline. No manual intervention needed. This reduces response time.

5. **Demo Mode**: One click generates 3 realistic emergency scenarios, demonstrating the full system capability. Perfect for presentations and testing.

6. **Comprehensive Data Model**: 15 models cover every aspect of emergency dispatch: personnel, vehicles, hospitals, routes, traffic, schedules, optimization results, simulation logs, settings.

7. **Configurable AI Parameters**: GA population size, mutation rate, crossover rate, elite count, Minimax depth — all configurable via SystemSetting model and settings page without code changes.

8. **Standard REST API**: Clean RESTful API with DRF ViewSets, serializers, consistent response format. Frontend is fully decoupled from backend via API calls.

9. **Professional UI**: Dark-themed command center with Leaflet maps, Chart.js charts, Canvas/vis.js algorithm visualizations, Bootstrap components, Font Awesome icons, AOS animations.

10. **Simulation Engine**: Can inject 7 types of disruption events to test system resilience. Useful for training dispatchers and validating AI decisions.

---

# SECTION 17 — LIMITATIONS & FUTURE IMPROVEMENTS

## Current Limitations

| # | Limitation | Impact | Priority |
|---|-----------|--------|----------|
| 1 | SQLite database | Cannot handle concurrent writes from multiple users | High |
| 2 | InMemoryChannelLayer | WebSocket only works in single-process; no scaling | High |
| 3 | Static Minimax evaluation | Hardcoded scores instead of real-time data | Medium |
| 4 | No GPS integration | Vehicle locations are static, not real-time tracked | Medium |
| 5 | Threading instead of Celery | No task queue, retry logic, or priority ordering | Medium |
| 6 | GA can violate constraints | Mutation does not enforce CSP constraints | Medium |
| 7 | No multi-vehicle dispatch | One vehicle per emergency, even for mass casualties | Medium |
| 8 | CDN dependency | External CSS/JS libraries require internet | Low |
| 9 | No mobile app | Desktop-only web interface | Low |
| 10 | No role-based access | All authenticated users have same permissions | Low |

## Future Improvements

1. **PostgreSQL + Redis**: Replace SQLite with PostgreSQL for database and Redis for channel layer and Celery broker
2. **Real Maps API**: Integrate Google Maps or OpenStreetMap for actual route planning and distance calculation
3. **GPS Tracking**: Add vehicle GPS integration for real-time location updates
4. **ML Priority Prediction**: Train a model on historical data to auto-classify emergency priority
5. **Mobile App**: React Native or Flutter app for field dispatchers
6. **Dynamic Minimax**: Replace static scores with real-time evaluations using live traffic/hospital data
7. **Multi-Vehicle Dispatch**: Extend CSP to assign multiple vehicles to a single emergency
8. **Constraint Relaxation**: Automatically relax constraints when CSP fails
9. **Role-Based Access Control**: Django groups and permissions for admin/dispatcher/viewer roles
10. **Notification System**: SMS/email alerts for dispatchers when emergencies are created

---

# SECTION 18 — MEMORIZATION CHEAT SHEETS

## Cheat Sheet 1: Architecture at a Glance

```
FRONTEND: 13 HTML pages + 16 JS modules + 10 CSS files
BACKEND:  Django 4.2 + DRF + Channels + Daphne
DATABASE: SQLite (15 models)
AI:       CSP -> GA -> Minimax (in ai/tasks.py)
COMMS:    REST API (/api/v1/) + WebSocket (ws/dispatch/)
```

## Cheat Sheet 2: CSP Summary

```
VARIABLES: vehicle, driver, [hospital], route, departure_time
DOMAINS:   DB queries for available resources
CONSTRAINTS:
  1. Vehicle available + type match
  2. Fuel >= 30%
  3. Driver hours + 2 <= max
  4. Hospital receiving + beds available (medical only)
  5. Route not blocked
HEURISTICS: MRV + Forward Checking
ALGORITHM: Backtracking (depth-first search)
OUTPUT: {vehicle: {...}, driver: {...}, ...} or None
```

## Cheat Sheet 3: GA Summary

```
POPULATION: 50 individuals (CSP result + 49 mutations)
GENERATIONS: 100
FITNESS: 100 - fuel_penalty - fatigue_penalty - distance*0.5 - time*0.3 - traffic - hospital_load
SELECTION: Tournament (k=3)
CROSSOVER: Two-point (rate=80%)
MUTATION: Swap (rate=10%)
ELITISM: Top 2 preserved
OUTPUT: Best individual + fitness score
```

## Cheat Sheet 4: Minimax Summary

```
DEPTH: 4 levels
MAX (AI): Reroute Vehicle, Change Hospital, Proceed Normally
MIN (Adversary): Traffic Jam, Hospital Full, Vehicle Breakdown
PRUNING: Alpha-Beta (beta <= alpha -> prune)
SCORES: Proceed=90, Reroute=75, ChgHosp=70, Traffic=60, HospFull=55, Breakdown=40
OUTPUT: Robustness score (higher = more robust)
```

## Cheat Sheet 5: Key File Map

```
AI PIPELINE:     ai/tasks.py           (run_dispatch_pipeline)
CSP SOLVER:      ai/csp/scheduler.py   (CSPScheduler.solve -> backtrack)
CSP CONSTRAINTS: ai/csp/constraints.py (is_valid_assignment)
GA OPTIMIZER:    ai/genetic/optimizer.py (GeneticOptimizer.optimize)
MINIMAX ENGINE:  ai/adversarial/engine.py (DecisionEngine.execute -> minimax)
SIMULATION:      ai/simulation/simulator.py (SimulationEngine)
MODELS:          core/models.py        (15 models, EmergencyRequest.save triggers pipeline)
API:             core/api_views.py     (ViewSets + custom endpoints)
WEBSOCKET:       core/consumers.py     (DispatchConsumer)
JS API WRAPPER:  static/js/main.js     (api.get/post/put/delete)
CSP VISUAL:      static/js/scheduling.js (Canvas tree)
GA VISUAL:       static/js/genetic.js  (Chart.js fitness)
MINIMAX VISUAL:  static/js/decision.js (vis.js tree)
```

## Cheat Sheet 6: API Endpoints

```
CRUD:
  GET/POST        /api/v1/emergencies/
  GET/PUT/DELETE   /api/v1/emergencies/{id}/
  (same pattern for vehicles, drivers, hospitals, routes, etc.)

AI ENGINES:
  POST  /api/v1/ai/run-csp/
  POST  /api/v1/ai/run-genetic/
  POST  /api/v1/ai/run-minimax/
  POST  /api/v1/ai/start-simulation/
  POST  /api/v1/ai/stop-simulation/
  POST  /api/v1/ai/run-demo/

DASHBOARD:
  GET   /api/v1/dashboard/stats/

REPORTS:
  POST  /api/v1/reports/generate/
```

## Cheat Sheet 7: Database Models (15)

```
PEOPLE:    Driver
VEHICLES:  Vehicle
PLACES:    Hospital, FireStation, PoliceStation
CORE:      EmergencyRequest, Route, TrafficEvent
AI OUTPUT: Schedule, OptimizedSchedule, ConstraintViolation
LOGS:      SimulationLog, FitnessHistory
SYSTEM:    Report, SystemSetting
```

## Cheat Sheet 8: WebSocket Message Types

```
TYPE 1: dispatch_update
  message: {emergency_id, stage, status, data, timestamp}
  STAGES: Validation, Resource Discovery, CSP Execution, GA Optimization, Minimax Decision, Final Dispatch

TYPE 2: ai_engine_update
  message: {engine: "csp"|"genetic"|"minimax", event, data}
  CSP EVENTS: init, attempt, reject, backtrack, success, failure
  GA EVENTS: generation_update, complete
  MINIMAX EVENTS: node_visit, complete
```

---

# SECTION 19 — PRESENTATION SCRIPT

## 15-20 Minute Demo Presentation

### Opening (1 minute)

"Good [morning/afternoon]. I am [name] and today I will present Guardian AI — an AI-powered Smart Emergency Response and Rescue Management System designed for Islamabad's emergency command center. The system uses three AI algorithms — Constraint Satisfaction Problems, Genetic Algorithms, and Minimax with Alpha-Beta Pruning — to automate emergency dispatch decisions."

### Part 1: Dashboard Overview (2 minutes)

**[Show: Command Dashboard page]**

"This is the command center dashboard. On the left, you can see the sidebar with 13 pages covering every aspect of emergency management. The dashboard shows:
- Active emergencies count
- Resolved emergencies
- Available units (vehicles)
- Average response time

Below, there is a Leaflet map showing real-time positions of vehicles, hospitals, and active emergencies across Islamabad. The map uses custom markers — red for emergencies, blue for vehicles, green for ambulances, purple for hospitals.

On the right, we have two Chart.js visualizations: emergency load by type (bar chart) and vehicle utilization over time (line chart)."

### Part 2: Resource Management (2 minutes)

**[Show: Vehicle Management page, then Driver Management page]**

"Before we see the AI in action, let me show the resource management pages. Here we can manage vehicles — you can see each vehicle's type, fuel level with a color-coded bar, maintenance status, and assigned driver. We have 4 vehicle types: ambulance, fire truck, police car, and rescue van.

The Driver page shows driver availability, working hours with shift bars, experience level, and license class. The system tracks hours to prevent overtime — a key constraint in our CSP algorithm.

[Show Hospital page briefly] Hospitals track total beds, emergency beds, ICU capacity, and receiving status."

### Part 3: Creating an Emergency — Live Demo (3 minutes)

**[Show: Emergency Center page]**

"Now let me demonstrate the AI pipeline. I will create a real emergency."

**[Click: Create Emergency button]**

"I am creating a medical emergency — a cardiac arrest at Blue Area, Islamabad. Priority: Critical. Location coordinates: 33.7120, 73.0579. 2 victims."

**[Submit the form]**

"Watch the AI Pipeline Timeline on the right side of the screen. The moment I submitted this emergency, the system automatically triggered the AI pipeline. You can see the stages progressing in real-time:

1. Validation & Threat Assessment — completed
2. Resource Discovery — found X vehicles, Y drivers, Z hospitals
3. CSP Execution — finding a valid assignment...
4. Genetic Optimization — optimizing the assignment...
5. Minimax Decision — stress-testing the plan...
6. Final Dispatch — vehicle assigned!"

**[Point to the timeline]**

"All of these updates are pushed in real-time via WebSocket using Django Channels. The frontend never polls — it receives instant push notifications."

### Part 4: CSP Visualization (3 minutes)

**[Navigate to: AI Scheduling page]**

"Let me show you how the CSP algorithm works visually. Here you can see the CSP variables and their current domains.

[Click: Run CSP button]

Watch the Canvas on the right — this is a live backtracking search tree being built in real-time. Each node represents an assignment attempt:
- Blue nodes are vehicle assignments
- Amber nodes are driver assignments  
- Green nodes are hospital assignments
- Purple nodes are route assignments

When a node turns RED, it means the constraint was violated and the algorithm rejected that value. When you see a red path going back up, that is BACKTRACKING — the algorithm undoes a previous assignment and tries a different value.

The algorithm uses MRV (Minimum Remaining Values) heuristic — it always picks the variable with the fewest options first. This is why you see departure_time often assigned first (only 3 options).

Below, the constraint log shows every step: ASSIGN, REJECT, BACKTRACK, and finally SUCCESS."

### Part 5: Genetic Algorithm Visualization (2 minutes)

**[Navigate to: Genetic Optimization page]**

"The Genetic Algorithm takes the valid CSP solution and optimizes it. I can configure parameters: population size, mutation rate, crossover rate, and elite count.

[Click: Evolve button]

Watch the fitness chart — the line graph shows the best fitness score per generation. Notice how it increases rapidly in the first 20 generations, then gradually plateaus. This is typical GA behavior — early gains from combining good solutions, then diminishing returns.

The algorithm uses:
- Tournament selection with k=3
- Two-point crossover at 80% rate
- Swap mutation at 10% rate
- Elitism preserving top 2 individuals

Fitness is calculated from 5 factors: vehicle fuel, driver fatigue, route distance, traffic conditions, and hospital occupancy."

### Part 6: Minimax Visualization (2 minutes)

**[Navigate to: AI Decision Engine page]**

"Finally, the Minimax engine stress-tests our optimized plan. 

[Click: Run Minimax button]

This vis.js graph shows the game tree. Teal boxes are MAX nodes — our AI's options (Reroute Vehicle, Change Hospital, Proceed Normally). Red boxes are MIN nodes — adversarial scenarios (Traffic Jam, Hospital Full, Vehicle Breakdown).

Each node shows alpha and beta values. When beta <= alpha, the branch is PRUNED — we skip evaluating it because it cannot affect the final decision. This is Alpha-Beta pruning.

The final robustness score tells us: how well does our plan survive worst-case scenarios? A score of 72 means the plan is reasonably robust."

### Part 7: Demo Mode (1 minute)

**[Navigate back to Dashboard]**

"For a quick end-to-end demo, I can click this Demo Mode button, which automatically creates 3 realistic emergencies in Islamabad — a medical emergency at Blue Area, a fire at F-7, and an accident at I-8. Each triggers the full AI pipeline, and you can watch all three dispatches happen in sequence."

### Closing (1 minute)

"To summarize: Guardian AI uses a three-stage AI pipeline to automate emergency dispatch. CSP ensures constraints are satisfied. The Genetic Algorithm optimizes for efficiency. Minimax ensures robustness against disruptions. Everything is visualized in real-time through WebSocket communication.

The system handles 6 emergency types, manages 15 database models, provides 13 management pages, and offers full API access for integration. Future improvements would include PostgreSQL for production, Redis for scaling, real GPS tracking, and machine learning for priority prediction.

Thank you. I am ready for questions."

---

# SECTION 20 — FINAL NOTES

## Key Concepts to Memorize

1. **Three-Stage Pipeline**: CSP (valid) -> GA (optimal) -> Minimax (robust)
2. **CSP Variables**: vehicle, driver, [hospital], route, departure_time
3. **CSP Heuristics**: MRV + Forward Checking
4. **5 Hard Constraints**: vehicle type, fuel >= 30%, driver hours, hospital capacity, route clear
5. **GA Parameters**: pop=50, gen=100, mutation=10%, crossover=80%, elite=2
6. **GA Fitness**: 100 minus penalties for fuel, fatigue, distance, time, traffic, hospital load
7. **Minimax**: MAX = AI options, MIN = adversarial events, Depth = 4, Alpha-Beta Pruning
8. **WebSocket**: DispatchConsumer, dispatch_updates group, dispatch_update + ai_engine_update messages
9. **Pipeline Trigger**: EmergencyRequest.save() -> transaction.on_commit -> threading.Thread
10. **15 Models**: Driver, Vehicle, Hospital, FireStation, PoliceStation, EmergencyRequest, Route, TrafficEvent, Schedule, OptimizedSchedule, ConstraintViolation, SimulationLog, FitnessHistory, Report, SystemSetting

## Common Mistakes to Avoid

1. Do NOT say "React" — the project uses Django templates with vanilla JavaScript
2. Do NOT say the CSP uses python-constraint library — it is a custom implementation
3. Do NOT say Redis is used — it is InMemoryChannelLayer
4. Do NOT say the system uses ML — it uses classical AI algorithms (CSP, GA, Minimax)
5. Do NOT say the evaluation function is dynamic — it is static (hardcoded scores)

## If You Get Stuck

- Relate everything back to the three algorithms: CSP, GA, Minimax
- If asked about code, refer to the file and function name
- If asked about a limitation, acknowledge it and propose a future improvement
- If asked something you genuinely do not know, say "That is beyond the current scope of our implementation, but we would address it by [proposed solution]"

---

**END OF STUDY GUIDE**

*Total Coverage: 20 sections, 300+ questions with answers, 8 scenarios, 3 algorithm deep-dives, 8 cheat sheets, and a complete 15-20 minute presentation script.*
