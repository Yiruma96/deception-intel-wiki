---
title: "[事件] Crypto Clipper剪贴板劫持木马借GitVenom与Triada替换钱包地址"
schema_version: "2.2"
hop: "Hop-35B"
category: "[高危权限诱导] Permission Inducement"
is_apt: false
region: "全球/巴西/土耳其/俄"
date: "2025-04"
tactics: ["Collection", "Impact"]
tags:
  - "Hop-35B"
  - "RealWorldCase"
---

# [事件] Crypto Clipper剪贴板劫持木马借GitVenom与Triada替换钱包地址

## 1. 事件摘要与核心载体
卡巴斯基 2025 年 2 月与 4 月连续披露，桌面端 GitHub 伪造开源工具行动 GitVenom（窃取约 5 枚 BTC，约 48.5 万美元）与移动端预装安卓木马 Triada（窃取逾 26.4 万美元）均集成剪贴板劫持（Crypto Clipper）模块，在用户复制粘贴加密钱包地址瞬间静默替换为攻击者地址。

## 2. 端侧交互行为链（4 阶段）
1. 在桌面端借高星伪造 GitHub 交易脚本分发，在移动端借假冒低价预装安卓机传播 → 2. 木马驻留后台持续监听操作系统剪贴板内容 → 3. 检测到复制 BTC/ETH/USDT 等钱包地址时毫秒级替换为攻击者预设地址 → 4. 受害者粘贴后未逐字核对即完成转账，资产永久失窃。

## 3. 权威披露原话与诱骗信号
> A clipper that searches the clipboard for crypto wallet addresses and replaces them with attacker-controlled addresses.

## 4. 3B Agent 端侧防御与检测要点
复制粘贴钱包地址后必须核对完整字符，拒绝使用来历不明的开源脚本与非官方渠道低价手机；端侧 Agent 监控后台无界面进程频繁篡改系统剪贴板的行为。

## 5. 权威一手信源
- [Kaspersky: Malicious Code in Fake GitHub Repositories (GitVenom)](https://www.kaspersky.com/blog/malicious-code-in-github/53085/)
- [Kaspersky: Triada Trojan Pre-installed on Android Smartphones](https://www.kaspersky.com/blog/trojan-in-fake-smartphones/53331/)

### 实测在野样本逆向剖析（直接挂载）
- [Triada (`io.publishertxo.eap` / `e3dedeed`) — 2026-02 仿GBWhatsApp修改版客户端+VPN流量劫持与Chrome 143 UA伪装实测逆向](samples/[sample]%20Triada_GBWhatsApp_io.publishertxo.eap_e3dedeed.md)
