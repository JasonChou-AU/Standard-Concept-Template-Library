## Summary of Changes

### 1. Project Infrastructure
* **Build System Migration**: Added `pyproject.toml` to transition the project to a modern build system. 
* **Impact**: This streamlines dependency management and enhances package distribution efficiency.

### 2. Affordance Knowledge Integration
* **`code/Bottle/knowledge_definitions.py`**: Implemented `body_affordance` logic specifically for cylindrical geometric templates.
* **`code/Laptop/knowledge_definitions.py`**: Integrated `base_affordance` to define and detect graspable regions for base components.

### 3. Visualization Enhancement
* **Multi-class Rendering**: Refactored `visualize.py` to support multi-class affordance visualization.
* **Clarity**: Different affordance types are now distinguished by unique color encodings (color-coded) for better interpretability during visual inspection.


   
