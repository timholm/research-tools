# spatial-ground

**Language:** python
**Source:** http://arxiv.org/abs/2603.19166v1
**Estimated lines:** 230

## Problem

VLMs struggle with complex metric-semantic language queries like 'two meters right of the fridge' that require composing spatial relations with metric constraints.

## Solution

Build a spatial query decomposer that breaks complex metric-semantic queries into structured subcomponents, grounds each via VLM, and probabilistically composes results to produce metrically consistent 3D positions.

## Expected Files

["spatial_ground.py","composer.py","README.md","test_spatial_ground.py"]
