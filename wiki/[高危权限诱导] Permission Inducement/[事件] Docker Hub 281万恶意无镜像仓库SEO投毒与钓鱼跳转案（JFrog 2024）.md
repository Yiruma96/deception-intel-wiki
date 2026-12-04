---
title: "[事件] Docker Hub 281万恶意无镜像仓库SEO投毒与钓鱼跳转案（JFrog 2024）"
category: "高危权限诱导"
hop: "Hop 30B"
active_period: "2021–2024-04"
region: "全球搜索盗版软件与电子书用户"
target_os: "Windows / Web"
schema_version: v2.2
status: verified
sources_count: 1
tags:
  - 事件档案
  - 高危权限诱导
  - "Hop 30B"
---

# [事件] Docker Hub 281万恶意无镜像仓库SEO投毒与钓鱼跳转案（JFrog 2024）

> **归属类别**：`[高危权限诱导] Permission Inducement` ｜ **活跃周期**：2021–2024-04 ｜ **主要波及地区**：全球搜索盗版软件与电子书用户 ｜ **目标端侧**：Windows / Web ｜ **关联组织/家族**：自动化 Docker Hub SEO 投毒网络（20.8 万账号）

## 一、事件核心摘要

JFrog Security（2024-04）披露在 Docker Hub 上查获高达 **281 万个**恶意仓库（占全站公开仓库 18.7%，涉及 208,739 个账号）：仓库内并无真实容器镜像，仅靠 Docker Hub 高权重域名发布 SEO 描述截流，将访客导流至 `freehtmlvalidator.exe` 下载器或电子书钓鱼站。

## 二、4 阶段端侧诱骗与交互行为链

- 1. 自动化批量注册 20 万账号：在 Docker Hub 批量创建 281 万个仅含诱导简介、无实际镜像的空壳仓库。
- 2. 借平台权重霸占搜索引擎：针对盗版软件、外挂与免费电子书长尾词霸占搜索前列。
- 3. 跳转钓鱼站或恶意下载器：用户点击简介内短链落入电子书钓鱼站（`rd.lesac.ru`）或下载器。
- 4. 端侧落地持久化木马：执行 `freehtmlvalidator.exe` 等载荷并建计划任务持久化。

## 三、关键指标、损失数据与伪装特征（IoCs / Markers）

- 恶意仓库总数：281 万个（占全站 18.7%）；Downloader 145.3 万个、eBook Phishing 106.9 万个。

## 四、一手权威报告逐字原话

> Our research reveals that nearly 20% of these public repositories (almost three million repositories!) actually hosted malicious content.

## 五、端侧安全检测智能体防御锚点（SG / HSDR / page-tagger / 3B Agent）

- SG/page-tagger: 对高权重开发平台（Docker Hub/GitHub）中无代码/无镜像但含外跳短链的 SEO 文本页降权预警。

## 六、一手权威信源

- [JFrog Security discovers coordinated attacks on Docker Hub planting millions of malicious repositories](https://jfrog.com/blog/attacks-on-docker-with-millions-of-malicious-repositories-spread-malware-and-phishing-scams/)
