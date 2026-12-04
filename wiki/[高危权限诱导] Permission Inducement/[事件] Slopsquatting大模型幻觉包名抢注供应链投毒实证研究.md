---
title: "[事件] Slopsquatting大模型幻觉包名抢注供应链投毒实证研究"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-40A"
category: "[高危权限诱导] Permission Inducement"
is_apt: false
region: "全球/PyPI与npm"
date: "2025-08"
tactics: ["Resource Development", "Initial Access"]
tags:
  - "Hop-40A"
  - "RealWorldCase"
---

# [事件] Slopsquatting大模型幻觉包名抢注供应链投毒实证研究

## 1. 事件摘要与核心载体
USENIX Security 2025 杰出论文研究测试 16 个主流代码大模型生成的 57.6 万份代码样本，证实商业模型包名幻觉率至少 5.2%、开源模型高达 21.7%（共发现 205,474 个唯一不存在幻觉包名，且 43% 具有高度可复现性），攻击者可提前在 PyPI/npm 抢注高频幻觉包名实现“Slopsquatting”守株待兔式投毒。

## 2. 端侧交互行为链（4 阶段）
1. 攻击者批量探测主流代码大模型反复虚构的不存在包名并在 PyPI/npm 抢注植入恶意安装脚本 → 2. 开发者使用 AI 编程助手生成代码并获得含该幻觉包名的安装命令 → 3. 开发者信任 AI 推荐直接一键复制执行 `pip`/`npm install` → 4. 恶意包在安装钩子阶段静默窃取本地环境变量与密钥。

## 3. 权威披露原话与诱骗信号
> the average percentage of hallucinated packages is at least 5.2% for commercial models and 21.7% for open-source models, including a staggering 205,474 unique examples of hallucinated

## 4. 3B Agent 端侧防御与检测要点
切勿盲目复制安装 AI 助手推荐的陌生第三方依赖包，在开发机与 CI 流程中引入依赖包年龄/下载量基线核验与私有制品库白名单。

## 5. 权威一手信源
- [USENIX Security 2025: Package Hallucinations in Code LLMs (Spracklen et al.)](https://www.usenix.org/conference/usenixsecurity25/presentation/spracklen)
