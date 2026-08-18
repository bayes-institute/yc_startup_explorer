# Measure: Battery Lab Data Management | Ionworks

**URL:** https://ionworks.com/solutions/measure
**Description:** Ionworks gives battery R&D teams structured data management for cycling data, cell metadata, and test measurements in one system of record.

---

## Stop reformatting cycler data. Start doing engineering.

Ionworks gives battery R&D teams structured data management for cycling data, cell metadata, and test measurements in one system of record.

### The structure problem in battery lab data

Most battery labs have plenty of data. The information exists, but it is scattered across formats, folders, and tools in ways that make it hard to use reliably.

01

Cycler data arrives in incompatible formats

A lab running Maccor and Neware simultaneously gets two different file formats with different column names, step conventions, and cycle definitions. Before anyone can compare results across test stations, someone writes a format-specific parser. Those parsers accumulate. They break when firmware updates change export schemas. The format problem never actually gets solved.

02

Metadata drifts away from measurements

Cell specifications, electrode compositions, electrolyte details, and formation parameters live in spreadsheets or lab notebooks that are updated on a different cadence than the cycling data they describe. Six months later, an engineer trying to reproduce a result has to reconstruct which cell was tested under which conditions. That reconstruction is where errors enter.

03

Analysis time goes to data plumbing

Every new analysis begins with file parsing, column renaming, and manual joins between test data and metadata. The team's Python scripts accumulate format-handling code that has nothing to do with battery science. Test engineers spend time on plumbing. Modelers wait for clean inputs. Two analysts looking at the same dataset may not be working from the same baseline.

#### Cycler data arrives in incompatible formats

A lab running Maccor and Neware simultaneously gets two different file formats with different column names, step conventions, and cycle definitions. Before anyone can compare results across test stations, someone writes a format-specific parser. Those parsers accumulate. They break when firmware updates change export schemas. The format problem never actually gets solved.

#### Metadata drifts away from measurements

Cell specifications, electrode compositions, electrolyte details, and formation parameters live in spreadsheets or lab notebooks that are updated on a different cadence than the cycling data they describe. Six months later, an engineer trying to reproduce a result has to reconstruct which cell was tested under which conditions. That reconstruction is where errors enter.

#### Analysis time goes to data plumbing

Every new analysis begins with file parsing, column renaming, and manual joins between test data and metadata. The team's Python scripts accumulate format-handling code that has nothing to do with battery science. Test engineers spend time on plumbing. Modelers wait for clean inputs. Two analysts looking at the same dataset may not be working from the same baseline.

### What Ionworks provides

Multi-vendor cycler ingestion

The ionworksdata Python library reads raw files from Maccor, Neware, Arbin, BioLogic, and Novonix through named readers and normalizes them into a common time-series format. Computed columns for capacity, energy, and step tracking are added automatically.

Cell-centric data organization

Records are organized around Cell Specifications, Cell Instances, and Cell Measurements. Every measurement links to the cell it came from and the conditions it was tested under.

Connected data layers

Time-series data, step summaries, and cycle metrics are stored as connected layers within each measurement. A summary value can always be traced back to the underlying time-series record. Checkpoint measurements like cell images and thickness values sit in the same framework.

Programmatic and visual access

The Python SDK and REST API give analysis scripts and modeling pipelines direct access to structured data. Ionworks Studio provides a browser-based interface for upload, filtering, and visualization. Both work from the same measurement records. Once data lands, Operate shows which Arbin, Maccor, Neware, or BioLogic channels are free, occupied, or stale so test engineers and scheduling teams share one picture of the rack.

#### Multi-vendor cycler ingestion

The ionworksdata Python library reads raw files from Maccor, Neware, Arbin, BioLogic, and Novonix through named readers and normalizes them into a common time-series format. Computed columns for capacity, energy, and step tracking are added automatically.

#### Cell-centric data organization

Records are organized around Cell Specifications, Cell Instances, and Cell Measurements. Every measurement links to the cell it came from and the conditions it was tested under.

#### Connected data layers

Time-series data, step summaries, and cycle metrics are stored as connected layers within each measurement. A summary value can always be traced back to the underlying time-series record. Checkpoint measurements like cell images and thickness values sit in the same framework.

#### Programmatic and visual access

The Python SDK and REST API give analysis scripts and modeling pipelines direct access to structured data. Ionworks Studio provides a browser-based interface for upload, filtering, and visualization. Both work from the same measurement records. Once data lands, Operate shows which Arbin, Maccor, Neware, or BioLogic channels are free, occupied, or stale so test engineers and scheduling teams share one picture of the rack.

### How it works in Ionworks

01

Process and upload cycling data

The ionworksdata library processes raw cycler files into a common format through named readers (maccor, neware, biologic_mpt, and others). Time-series output includes automatically computed fields for step count, charge and discharge capacity, and charge and discharge energy. Original vendor-specific step and cycle values are preserved so nothing is lost during normalization.

Once processed, the Ionworks API handles upload. The CellMeasurementClient manages measurement data and supports scalable handling of large test datasets. Teams script the full ingestion pipeline in Python, making it repeatable across projects.

02

Structure measurements around cells

Ionworks organizes data in a hierarchy: Cell Specification, Cell Instance, Cell Measurement, with time-series data, step summaries, and cycle metrics accessible under each measurement record. Step summaries can be extracted directly from processed time-series data.

Beyond cycling data, Ionworks stores checkpoint measurements: non-time-series records captured at specific points in a test campaign, such as cell images, thermal camera output, or thickness measurements. All data associated with a cell is accessible through one system.

03

Visualize and review in Studio

Ionworks Studio provides interactive tools for uploading, organizing, and visualizing cycling data in the browser. Engineers filter datasets, compare cycling curves, and inspect step or cycle summaries without writing code.

Studio is one access layer alongside the Python SDK and REST API. A test engineer might use Studio to spot-check a batch of new results while a modeler pulls the same data programmatically for a parameterization script. For rack-level occupancy and scheduling across Arbin, Maccor, Neware, and BioLogic channels, see Operate.

04

Connect to model-driven workflows

Structured lab data is the starting point for battery model development. When time-series measurements, step summaries, and cell metadata are organized and accessible through an API, parameterization workflows pull real experimental inputs directly rather than re-parsing raw files.

Ionworks connects Measure to Train, Predict, and Optimize as part of the broader Simulation OS. For teams using PyBaMM, Ionworks provides the structured data infrastructure that modeling code assumes but does not provide on its own.

#### Process and upload cycling data

The ionworksdata library processes raw cycler files into a common format through named readers (maccor, neware, biologic_mpt, and others). Time-series output includes automatically computed fields for step count, charge and discharge capacity, and charge and discharge energy. Original vendor-specific step and cycle values are preserved so nothing is lost during normalization.

Once processed, the Ionworks API handles upload. The CellMeasurementClient manages measurement data and supports scalable handling of large test datasets. Teams script the full ingestion pipeline in Python, making it repeatable across projects.

#### Structure measurements around cells

Ionworks organizes data in a hierarchy: Cell Specification, Cell Instance, Cell Measurement, with time-series data, step summaries, and cycle metrics accessible under each measurement record. Step summaries can be extracted directly from processed time-series data.

Beyond cycling data, Ionworks stores checkpoint measurements: non-time-series records captured at specific points in a test campaign, such as cell images, thermal camera output, or thickness measurements. All data associated with a cell is accessible through one system.

#### Visualize and review in Studio

Ionworks Studio provides interactive tools for uploading, organizing, and visualizing cycling data in the browser. Engineers filter datasets, compare cycling curves, and inspect step or cycle summaries without writing code.

Studio is one access layer alongside the Python SDK and REST API. A test engineer might use Studio to spot-check a batch of new results while a modeler pulls the same data programmatically for a parameterization script. For rack-level occupancy and scheduling across Arbin, Maccor, Neware, and BioLogic channels, see Operate.

#### Connect to model-driven workflows

Structured lab data is the starting point for battery model development. When time-series measurements, step summaries, and cell metadata are organized and accessible through an API, parameterization workflows pull real experimental inputs directly rather than re-parsing raw files.

Ionworks connects Measure to Train, Predict, and Optimize as part of the broader Simulation OS. For teams using PyBaMM, Ionworks provides the structured data infrastructure that modeling code assumes but does not provide on its own.

### Frequently asked questions

Q01
Which cycler formats does Ionworks support?
+
The ionworksdata Python library processes raw files from Maccor, Neware, BioLogic, Arbin, and Novonix into a common format. The read.time_series function normalizes column names and automatically adds computed fields including step count, charge and discharge capacity, and charge and discharge energy.
Q02
Can Ionworks store both raw time-series data and summaries?
+
Yes. Time-series data, step summaries, and cycle metrics are stored as connected layers within each cell measurement record. Ionworks also supports checkpoint measurements such as cell images, thermal camera data, and thickness values alongside cycling data.
Q03
Is Ionworks only for simulation teams?
+
No. Ionworks serves as the system of record for battery R&D data. Test engineers use Studio for structured upload and review. Analysts pull data through the Python SDK or REST API. Modelers connect lab data to parameterization and simulation workflows. The data management layer stands on its own.
Q04
How do test engineers see which channels are free?
+
Operate is the channel wall for the lab: occupied, stale, and free status across cyclers, plus a test scheduler for the next run. It sits on the same structured measurements as Measure. Request a seeded Operate demo.

### Your cycler data is already scattered. Let’s fix that.

Import from Maccor, Neware, BioLogic, or Arbin and have structured, well-attributed test data in one session. See Operate when you are ready to manage the channels that produced it.
