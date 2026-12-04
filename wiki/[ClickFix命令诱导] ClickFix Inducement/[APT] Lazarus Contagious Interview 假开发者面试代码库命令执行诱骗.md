---
title: "[APT] Lazarus Contagious Interview 假开发者面试代码库命令执行诱骗"
schema_version: "2.2"
hop: "Hop-32B"
category: "[ClickFix命令诱导] ClickFix Inducement"
is_apt: true
region: "全球/科技与Web3"
date: "2024-11"
tactics: ["Initial Access", "Execution"]
tags:
  - "Hop-32B"
  - "APT"
---

# [APT] Lazarus Contagious Interview 假开发者面试代码库命令执行诱骗

## 1. 事件摘要与核心载体
朝鲜关联团伙发起的 Contagious Interview 行动长期冒充科技与区块链公司招聘官，通过求职平台向开发者发送含隐藏恶意脚本的开源代码仓库，诱导应聘者在本地终端运行测试代码，从而静默植入 BeaverTail 与 InvisibleFerret 窃取加密钱包与凭证。

## 2. 端侧交互行为链（4 阶段）
1. 假冒科技公司 HR 或技术主管在招聘平台邀约高薪远程面试 → 2. 向开发者发送托管在代码平台的“面试技术评测项目”仓库 → 3. 诱导开发者在本地开发环境克隆代码并执行构建/运行命令 → 4. 隐藏在依赖或前端脚本中的载荷静默窃取浏览器钱包插件、密钥与系统文件。

## 3. 权威披露原话与诱骗信号
> 未在公开摘要中披露逐字面试聊天原文（核心话术为要求下载并本地运行面试代码评测项目）。

## 4. 3B Agent 端侧防御与检测要点
所有外部面试代码必须在隔离容器或无个人资产的沙箱虚拟机中运行；3B Agent 识别“陌生招聘项目 + 本地执行脚本后访问浏览器钱包目录”的高危模式。

## 5. 权威一手信源
- [Unit 42: North Korea Campaigns Targeting Job Hunters](https://unit42.paloaltonetworks.com/two-campaigns-by-north-korea-bad-actors-target-job-hunters/)
- [Unit 42: North Korean Threat Actors Lure Tech Job Seekers](https://unit42.paloaltonetworks.com/north-korean-threat-actors-lure-tech-job-seekers-as-fake-recruiters/)
