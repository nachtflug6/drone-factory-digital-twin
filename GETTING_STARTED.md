# GETTING_STARTED.md

# Getting Started with the Drone Factory Digital Twin Project

Welcome! This document will help you get up and running with the project in 5 minutes.

## 1. Quick Setup (2 minutes)

```bash
# Navigate to project
cd drone-factory-digital-twin

# Create Python virtual environment
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Verify installation
python examples/basic_simulation.py
```

You should see output like:
```
======================================================================
Drone Factory Digital Twin - Basic Simulation Example
======================================================================

[1/4] Setting up configuration...
[2/4] Initializing system...
[3/4] Running simulation...
[4/4] Simulation results:
✓ Simulation completed successfully!
```

## 2. Understand the Project (2 minutes)

Read these files in order:

1. **[README.md](README.md)** — Project overview and objectives
2. **[docs/PROJECT_PHASES.md](docs/PROJECT_PHASES.md)** — 5-phase roadmap with timeline
3. **[docs/ARCHITECTURE.md](docs/ARCHITECTURE.md)** — System design patterns

## 3. Start Phase 1: System Analysis (1 minute)

Your first task is to analyze the provided documentation:

### What to do:
1. Open **Kod_WSConv_Sven2022.pdf** (the drone factory documentation)
2. Follow the guide in **[docs/PLC_DOCUMENTATION.md](docs/PLC_DOCUMENTATION.md)**
3. Create a document listing:
   - All major components (motors, conveyors, sensors, etc.)
   - Their inputs/outputs
   - State machines
   - Timing constraints

### Example: You should find something like this:
```
Motor 1
├─ States: IDLE, ACCELERATING, RUNNING, DECELERATING, ERROR
├─ Inputs: START_SIGNAL, STOP_SIGNAL, ERROR_SIGNAL
├─ Outputs: RUNNING, SPEED_RPM, ERROR_FLAG
└─ Timing: ~2 seconds to accelerate to full speed
```

## 4. Key Concepts (Optional Reading)

### Digital Twin
A virtual replica of the drone factory that:
- Executes the system logic from documentation
- Runs much faster than real-time (24 hours in <1 hour)
- Can be studied, analyzed, and modified safely

### Your Job
Translate the PLC documentation into Python code that:
1. **Represents** all system components
2. **Encodes** all documented behavior
3. **Verifies** the logic matches documentation
4. **Simulates** extended operation
5. **Analyzes** resulting behavior

### Timeline
- **Phase 1 (1-2 weeks):** Analyze documentation and design
- **Phase 2 (2-3 weeks):** Implement components in Python
- **Phase 3 (1-2 weeks):** Write tests and verify
- **Phase 4 (1-2 weeks):** Build simulator and logger
- **Phase 5 (2-3 weeks):** Analyze results

## 5. Repository Structure

```
drone-factory-digital-twin/
├── README.md                              # Start here!
├── docs/                                  # Comprehensive guides
│   ├── PROJECT_PHASES.md                  # Phase breakdown
│   ├── ARCHITECTURE.md                    # Design patterns
│   ├── PLC_DOCUMENTATION.md               # How to analyze docs
│   ├── SIMULATION_GUIDE.md                # How to simulate
│   ├── LOGGING_SPECIFICATION.md           # Data format
│   └── VERIFICATION_CHECKLIST.md          # How to verify
├── src/                                   # Your implementation
│   ├── mock_up/                           # Core system model
│   │   ├── components.py                  # Component classes (START HERE)
│   │   ├── state.py                       # System state
│   │   ├── logic.py                       # Control logic
│   │   └── config.py                      # Configuration
│   ├── simulation/                        # Simulator (for Phase 4)
│   ├── logging/                           # Logger (for Phase 4)
│   └── verification/                      # Tests (for Phase 3)
├── tests/                                 # Unit tests
│   └── unit/
│       └── test_motor.py                  # Example test
├── data/                                  # Simulation outputs
│   ├── logs/                              # Simulation logs
│   └── embeddings/                        # Optional: ML embeddings
├── examples/                              # Example code
│   └── basic_simulation.py                # Try: python examples/basic_simulation.py
└── requirements.txt                       # Dependencies
```

## 6. Where to Go Next

Choose your next step:

### To understand the system:
→ Read [docs/PLC_DOCUMENTATION.md](docs/PLC_DOCUMENTATION.md)

### To understand the project timeline:
→ Read [docs/PROJECT_PHASES.md](docs/PROJECT_PHASES.md)

### To understand the code structure:
→ Read [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md)

### To start implementing:
→ Edit [src/mock_up/components.py](src/mock_up/components.py)

### To set up your IDE:
→ Read [docs/SETUP.md](docs/SETUP.md)

## 7. Common Commands

```bash
# Run the basic example
python examples/basic_simulation.py

# Run unit tests
pytest tests/ -v

# Run with coverage report
pytest tests/ --cov=src/mock_up

# View project structure
tree  # or: ls -la

# Check Python version
python --version  # Should be 3.9 or higher
```

## 8. Troubleshooting

### "Module not found" errors
```bash
# Make sure virtual environment is activated
source venv/bin/activate  # Linux/macOS
venv\Scripts\activate      # Windows
```

### "pytest: command not found"
```bash
# Install test dependencies
pip install -r requirements.txt
```

### Can't view the PDF documentation
- Download [Kod_WSConv_Sven2022.pdf](Kod_WSConv_Sven2022.pdf)
- Use any PDF reader (Adobe, browser, etc.)

## 9. Important Reminders

✓ **Always work in the virtual environment**  
✓ **Read documentation before coding**  
✓ **Commit code frequently with clear messages**  
✓ **Write tests as you code**  
✓ **Ask questions when something is unclear**  

## 10. Getting Help

If you're stuck:

1. **Check the documentation** — Most questions are answered in [docs/](docs/)
2. **Look at examples** — [examples/basic_simulation.py](examples/basic_simulation.py) shows patterns
3. **Review similar code** — Find related components in [src/mock_up/components.py](src/mock_up/components.py)
4. **Run tests** — `pytest tests/ -v` shows expected behavior
5. **Add print statements** — Debug by printing intermediate values

## Ready to Start?

**→ Next:** Open [docs/PROJECT_PHASES.md](docs/PROJECT_PHASES.md) and begin Phase 1!

---

**Questions?** Review the documentation files listed above. You'll find detailed guides for every major task.

**Good luck!** 🚀
