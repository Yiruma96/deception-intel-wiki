---
title: "[事件] Objective-See深度剖析Google竞价广告与朝鲜假CEO视频会议ClickFix诱导macOS终端粘贴及BlockBlock清空剪贴板防御"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-02"
hop: "Hop-122B"
ui_self_check: "macOS用户不仅在Google赞助广告搜索常见Mac问题时遭遇ClickFix，更在朝鲜黑产假冒CEO的视频会议中被以“电脑音频故障”为由引导向Terminal按⌘+V粘贴排障命令，从而零漏洞感染系统。"
---

# [事件] Objective-See深度剖析Google竞价广告与朝鲜假CEO视频会议ClickFix诱导macOS终端粘贴及BlockBlock清空剪贴板防御

## 0. §四.4 界面诱骗一句话自检
> macOS用户不仅在Google赞助广告搜索常见Mac问题时遭遇ClickFix，更在朝鲜黑产假冒CEO的视频会议中被以“电脑音频故障”为由引导向Terminal按⌘+V粘贴排障命令，从而零漏洞感染系统。

## 1. 事件摘要与核心载体
Objective-See于2026年2月15日发表专题《ClickFix: Stopped at ⌘+V》，结合Moonlock Lab与Google披露的实战案例还原macOS ClickFix两大高危诱骗场景：一是黑产购买Google Sponsored搜索广告并滥用Anthropic公共页面等合法平台托管恶意引导（单日即触达逾1.5万名Mac搜索用户）；二是朝鲜背景攻击者假冒企业CEO发起视频通话，谎称受害者电脑存在音频故障并实时指挥其在Terminal粘贴运行“音频排障命令”植入后门；为此BlockBlock v2.3.0推出粘贴保护模式，检测向终端应用的⌘+V粘贴动作并立即调用generalPasteboard clearContents清空恶意命令同时弹窗告警。

## 2. 端侧交互行为链（4 阶段）
1. 黑产借Google赞助搜索广告、合法云平台托管页或朝鲜假冒CEO视频会议以“解决系统/音频故障”为诱饵 → 2. 诱导macOS用户复制恶意Shell排障命令并打开Terminal准备按下⌘+V粘贴 → 3. 端侧粘贴防护监测到⌘+V目标窗口为Terminal时，在命令执行前即时调用clearContents清空剪贴板并弹窗拦截 → 4. 既阻断绕过Gatekeeper的零漏洞命令执行，又通过单实例信任机制降低普通开发者告警疲劳

## 3. 权威披露核心信号与界面诱骗机制
> 从Google赞助搜索广告到朝鲜假冒CEO视频会议“音频排障”话术，ClickFix已成macOS高频社工入口，在Terminal ⌘+V粘贴瞬间清空剪贴板可形成通用前置防线。

## 4. 3B Agent 端侧防御与检测要点
端侧3B Agent与HSDR在识别会议软件通话态或网页复制事件紧接Terminal ⌘+V粘贴动作时，应强制执行剪贴板高危命令审计与拦截提示。

## 5. 权威一手信源
- [ClickFix: Stopped at ⌘+V - Objective-See's Blog](https://objective-see.org/blog/blog_0x85.html)
