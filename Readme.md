# Task 1- Video Processing Performance Analysis using FFmpeg

## Overview

This project analyzes the impact of frame rate (FPS) on CPU usage in a video streaming and decoding pipeline using FFmpeg.

The goal is to simulate a real-world video ingestion system and observe how system resources behave under varying workloads.

---

## Approach

### 1. Video Streaming Setup

A sample video was streamed over UDP to simulate a live camera feed.

```bash
ffmpeg -re -stream_loop -1 -i test.mp4 -r <FPS> -c:v libx264 -f mpegts udp://127.0.0.1:1234
```

* `-re`: Simulates real-time streaming
* `-stream_loop -1`: Loops video infinitely
* `-r`: Controls frame rate (FPS)
* `-c:v libx264`: Re-encodes video to apply FPS change

---

### 2. Video Decoding

The incoming stream was decoded using FFmpeg:

```bash
ffmpeg -i udp://127.0.0.1:1234 -f null -
```

---

### 3. CPU Monitoring

CPU usage was monitored using:

```bash
pidstat -u -C ffmpeg 1
```

* CPU readings were collected every second
* Initial transient values were ignored
* Average CPU usage was calculated for each FPS

---

## Experiment Setup

Frame rates tested:

* 3 FPS
* 6 FPS
* 12 FPS
* 24 FPS

---

## Results

| FPS | CPU Usage (%) |
| --- | ------------- |
| 3   | 20            |
| 6   | 28            |
| 12  | 43            |
| 24  | 60            |

---

## Graph

The relationship between FPS and CPU usage is shown below:

![CPU vs FPS](cpu_vs_fps.png)

---

## Observations

* CPU usage increases with higher FPS
* More frames per second result in higher decoding workload
* The relationship is approximately increasing, though minor fluctuations were observed due to system-level variations

---

## Challenges Faced

* Initial FPS changes were not reflected due to stream copy mode
* CPU measurements were inconsistent when incorrect processes were monitored
* Low workload scenarios did not show clear CPU variation

---

## Improvements Made

* Re-encoded video to correctly control FPS
* Increased FPS range to better observe system behavior
* Ensured isolation of decoding process for accurate CPU measurement

---

## Conclusion

This experiment demonstrates how frame rate directly impacts CPU utilization in video processing pipelines. It highlights the importance of proper workload control and measurement techniques in real-world systems.

---

## Tools Used

* FFmpeg
* pidstat
* Python (matplotlib)

---



# Task 2- Video Codec Performance Comparison (H.264 vs H.265)

## Overview

This task compares the performance of two widely used video codecs: H.264 and H.265. The goal is to evaluate the trade-offs between compression efficiency (file size) and computational cost (CPU usage during decoding).

---

## Approach

### 1. Encoding

A sample video file was encoded into two formats:

#### H.264 Encoding

```bash
ffmpeg -i test.mp4 -c:v libx264 h264.mp4
```

#### H.265 Encoding

```bash
ffmpeg -i test.mp4 -c:v libx265 h265.mp4
```

Encoding converts the original video into compressed formats using different algorithms.

---

### 2. File Size Comparison

File sizes were compared using:

```bash
ls -lh h264.mp4 h265.mp4
```

---

### 3. Decoding and CPU Measurement

To measure computational cost, both videos were decoded using FFmpeg:

#### H.264 Decoding

```bash
ffmpeg -stream_loop -1 -i h264.mp4 -f null -
```

#### H.265 Decoding

```bash
ffmpeg -stream_loop -1 -i h265.mp4 -f null -
```

CPU usage was monitored using:

```bash
pidstat -u -C ffmpeg 1
```

* Videos were looped to ensure continuous decoding
* Initial readings were ignored
* Average CPU usage was recorded

---

## Results

| Codec | File Size | CPU Usage (%) |
| ----- | --------- | ------------- |
| H.264 | 1.2M      | 500           |
| H.265 | 464K      | 920           |

---

## Observations

* H.265 produced a smaller file size compared to H.264, demonstrating better compression efficiency
* H.265 decoding showed higher CPU usage compared to H.264. This is expected because H.265 uses more advanced compression techniques, which increase     computational complexity during decoding.


---

## Tools Used

* FFmpeg
* pidstat
* Linux 

---
