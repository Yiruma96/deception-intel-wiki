---
title: "[事件] Ultralytics PyPI库遭GitHub Actions工作流注入投毒植入挖矿木马"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-38A"
category: "[高危权限诱导] Permission Inducement"
is_apt: false
region: "全球/AI开发者"
date: "2024-12"
tactics: ["Initial Access", "Impact"]
tags:
  - "Hop-38A"
  - "RealWorldCase"
---

# [事件] Ultralytics PyPI库遭GitHub Actions工作流注入投毒植入挖矿木马

## 1. 事件摘要与核心载体
Wiz 与 Snyk 2024 年 12 月披露，热门计算机视觉库 `ultralytics` 因仓库 GitHub Actions 工作流未转义外部分支名参数，遭外部恶意 PR 触发代码执行并窃取 PyPI 发布令牌，连续推送 4 个捆绑 XMRig 挖矿程序的受污染版本波及大量 AI 训练与 Colab 环境。

## 2. 端侧交互行为链（4 阶段）
1. 外部构造恶意分支名提交 Pull Request 触发工作流命令注入 → 2. 窃取 CI/CD 构建凭证与 PyPI 发布令牌并污染缓存 → 3. 向 PyPI 推送 4 个捆绑挖矿载荷的恶意版本 → 4. 开发者与 AI 节点执行 `pip install` 后在后台静默消耗算力挖矿。

## 3. 权威披露原话与诱骗信号
> The attacker manipulated GitHub Actions by exploiting branch names in pull requests to execute arbitrary code, bundling a cryptominer into the package.

## 4. 3B Agent 端侧防御与检测要点
禁止在 `pull_request_target` 工作流中直接拼接不可信分支名与 PR 标题；PyPI 发布全面切换为 OIDC 可信发布者并配置环境审批。

## 5. 权威一手信源
- [Wiz Blog: Ultralytics AI Library Hacked via GitHub for Cryptomining](https://www.wiz.io/blog/ultralytics-ai-library-hacked-via-github-for-cryptomining)
