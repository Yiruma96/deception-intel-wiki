---
title: "[事件] Apple Platform Security《App code signing process》剖析macOS代码签名与公证解耦机制、离线票据装订及MAC权限绑定"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2021-02"
hop: "Hop-142B"
ui_self_check: "Apple官方阐明macOS 10.15+代码签名（证明身份与完整性）与公证（证明已过Apple恶意扫描）相互独立且可由不同主体完成，且系统强制访问控制（MAC）严格依赖代码签名方可启用受保护Entitlements。"
---

# [事件] Apple Platform Security《App code signing process》剖析macOS代码签名与公证解耦机制、离线票据装订及MAC权限绑定

## 0. §四.4 界面诱骗一句话自检
> Apple官方阐明macOS 10.15+代码签名（证明身份与完整性）与公证（证明已过Apple恶意扫描）相互独立且可由不同主体完成，且系统强制访问控制（MAC）严格依赖代码签名方可启用受保护Entitlements。

## 1. 事件摘要与核心载体
Apple官方《Apple Platform Security — App code signing process in macOS》厘清了macOS软件分发信任链的两个核心概念边界：在macOS 10.15及更高版本中，代码签名（Developer ID证书保证发布者身份与二进制未被篡改）与Apple公证（Notarization票据证明代码已提交Apple扫描且当时未检出已知恶意软件）相互独立、甚至可由分发链中不同主体完成，且任何人均可将公证票据离线装订（Staple）至应用而不破坏开发者签名；同时，macOS强制访问控制（MAC）严格要求代码签名才能启用受系统保护的Entitlements（如防火墙穿透等），直接决定了黑产盗买Developer ID证书与规避离线票据验证的博弈策略。

## 2. 端侧交互行为链（4 阶段）
1. 黑产通过地下市场采购或盗用合法Apple Developer ID证书为macOS窃密木马签名并尝试骗过Notarization公证扫描 → 2. 将公证票据离线装订（Staple）至假DMG/App包，使其在弱网或离线环境下依然顺利通过Gatekeeper初检 → 3. 凭借合法签名启用防火墙通行或特定系统Entitlements降低端侧怀疑 → 4. 端侧防线需结合证书注册时间、历史信誉与行为异常识别“合法签名+已公证”外壳下的窃密木马

## 3. 权威披露核心信号与界面诱骗机制
> Apple官方文档明确macOS代码签名与公证独立运作、票据可离线装订且不破坏签名，而MAC机制严格依赖代码签名启用受保护Entitlements。

## 4. 3B Agent 端侧防御与检测要点
端侧SG不应将“已签名且已公证”等同于绝对可信，需关联Developer ID首次出现时间、高频吊销关联家族与运行期异常脚本/密码框行为做联合判定。

## 5. 权威一手信源
- [App code signing process in macOS - Apple Platform Security](https://support.apple.com/guide/security/app-code-signing-process-sec3ad8e6e53/web)
