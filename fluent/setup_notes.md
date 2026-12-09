# Fluent setup notes

Fill in as the model is built.

- Ansys version:
- Models: steady, laminar, energy on, gravity off, no radiation
- Materials: air (constant properties at 40 °C), silicon (k = 148 W/m·K), board (orthotropic: k_in, k_thru per design)
- Chip heat generation: 30,000,000 W/m³
- Inlet: 1.5 m/s, 25 °C; outlet: pressure outlet
- Symmetry plane: half width
- Mesh: inflation on board and chip (first layer 0.05 mm, 8 layers); cell count:
- Convergence: residuals + max chip temperature monitor
