---
title: "[事件] Apple Platform Security《Gatekeeper and runtime protection》详述下载应用来源追溯（Provenance）与随机只读路径防同目录插件投毒"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2024-12"
hop: "Hop-142B"
ui_self_check: "Apple官方平台安全文档阐明Gatekeeper不仅校验首次打开签名与公证，还持续追踪已下载应用写入文件的来源（Provenance），并借随机只读路径（App Translocation）阻断恶意插件伴随良性App同目录静默加载。"
---

# [事件] Apple Platform Security《Gatekeeper and runtime protection》详述下载应用来源追溯（Provenance）与随机只读路径防同目录插件投毒

## 0. §四.4 界面诱骗一句话自检
> Apple官方平台安全文档阐明Gatekeeper不仅校验首次打开签名与公证，还持续追踪已下载应用写入文件的来源（Provenance），并借随机只读路径（App Translocation）阻断恶意插件伴随良性App同目录静默加载。

## 1. 事件摘要与核心载体
Apple官方《Apple Platform Security — Gatekeeper and runtime protection》系统阐述了现代macOS Gatekeeper的深层防线设计：除验证外部下载App/插件/PKG安装包的开发者签名、Apple公证（Notarization）与完整性并弹出首次运行防伪装确认框（防止将可执行程序伪装为普通数据文件诱骗双击）外，Gatekeeper还会追踪已下载软件后续写入文件的来源属性（Provenance），并在必要时将应用从随机化的只读路径打开（App Translocation），专门阻断攻击者将恶意插件与良性签名App打包在同一目录内借机自动加载的投毒链路；但文档同时确认除非受MDM策略限制，普通用户仍可手动覆写Gatekeeper策略运行任意软件。

## 2. 端侧交互行为链（4 阶段）
1. 攻击者将恶意可执行文件伪装为文档图标，或将恶意动态库/插件与合法签名App捆绑于同一DMG/压缩包中诱导下载 → 2. Gatekeeper首次打开时执行公证核验、追踪文件来源（Provenance）并通过随机只读路径隔离阻断同目录插件静默加载 → 3. 攻击者随即利用“用户未被MDM锁定时可手动覆写Gatekeeper”的策略口子，通过图文指引诱骗受害者手动放行或移出隔离目录 → 4. 端侧防线需联动MDM锁死非必要覆写并监控脱离随机只读路径后的异常伴随文件加载

## 3. 权威披露核心信号与界面诱骗机制
> Apple官方Gatekeeper文档指出其通过追踪下载软件写入文件来源（Provenance）与随机只读路径启动，专门防范伪装数据文件与同目录恶意插件投毒。

## 4. 3B Agent 端侧防御与检测要点
端侧HSDR应审计文件Provenance来源属性，对脱离App Translocation隔离目录后立即加载同目录未签名插件或二进制的异常行为触发阻断。

## 5. 权威一手信源
- [Gatekeeper and runtime protection in macOS - Apple Platform Security](https://support.apple.com/guide/security/gatekeeper-and-runtime-protection-sec5599b66df/web)
