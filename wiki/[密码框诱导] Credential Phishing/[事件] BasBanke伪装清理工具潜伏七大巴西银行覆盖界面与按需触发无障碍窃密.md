---
title: "[事件] BasBanke伪装清理工具潜伏七大巴西银行覆盖界面与按需触发无障碍窃密"
category: 密码框诱导
tags: [密码框诱导, BasBanke, 巴西银行木马, 覆盖层钓鱼, 按需触发诱导]
created: 2026-12-06
updated: 2026-12-06
---

# [事件] BasBanke伪装清理工具潜伏七大巴西银行覆盖界面与按需触发无障碍窃密

## 1. 事件与攻击范式概述
巴西活跃银行木马 BasBanke 常以系统清理工具（如 `CleanDroid`）为外壳潜伏，采用“按需功能触发”而非冷启动硬阻断以规避自动沙箱，内部将七大巴西主流银行（Itaú、Bradesco、Santander、Banco do Brasil 等）钓鱼覆盖页的 Activity 标签全部统一改写为外壳名，待诱导开启无障碍后定向弹出伪造登录框与反撤权拦截。

### 实测在野样本逆向剖析（直接挂载）
- [[[sample] BasBanke_CleanDroid7Banks_facb9c5a]] — 真机 UTG 实测巴西银行木马 BasBanke（`CleanDroid`），采用“点击首屏清理按钮才按需触发”规避冷启动沙箱，内置 7 家巴西银行原生钓鱼界面（`itaunormal`/`bradescoxim`/`santinha`/`brasilia1` 等）并将全部 Activity 标签伪装为 `CleanDroid`。
- [[[sample] BasBanke_MaxCuponsMarketingFlood_aed37f5c]] — 真机 UTG 实测巴西银行木马 BasBanke（`Max Cupons`），点击首屏 `Ativar Cupom!!` 才按需触发不可取消弹窗与 `onResume` 死循环重跳，并用“每周返现 20R$~190R$、官方支持”多行营销广告条目淹没系统无障碍说明，同时将引导文案全量字节数组加密。
