---
title: "[事件] 恶意搜索广告持续仿冒Claude与Codex及Homebrew诱骗macOS开发者执行终端命令投递MacSync与AMOS案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球与亚太"
date: "2026-11"
hop: "Hop-99B"
ui_self_check: "macOS程序员在搜索引擎检索Claude、ChatGPT Codex或包管理器Homebrew时点进排在首位的赞助商推广链接，看到页面给出熟悉的单行安装或环境验证命令复制进终端回车并输入开机密码后，电脑瞬间被植入MacSync或AMOS窃密木马。"
---

# [事件] 恶意搜索广告持续仿冒Claude与Codex及Homebrew诱骗macOS开发者执行终端命令投递MacSync与AMOS案

## 0. §四.4 界面诱骗一句话自检
> macOS程序员在搜索引擎检索Claude、ChatGPT Codex或包管理器Homebrew时点进排在首位的赞助商推广链接，看到页面给出熟悉的单行安装或环境验证命令复制进终端回车并输入开机密码后，电脑瞬间被植入MacSync或AMOS窃密木马。

## 1. 事件摘要与核心载体
Moonlock于2026年11月底结合Trend Micro对106个轮换恶意主机名的追踪联合披露：2026年全年已有数百个钓鱼站点通过购买搜索引擎赞助商广告（Malvertising），反复精准仿冒`Claude`、`Homebrew`、`ChatGPT Codex`、`Cursor IDE`与`Perplexity`等macOS技术人员高频检索的AI与开发工具官网；由于Mac开发者日常本就习惯从Homebrew官网复制单行`curl | bash`命令到Terminal安装软件，攻击者利用这一肌肉记忆在克隆官网展示几乎难辨真伪的安装/验证命令（甚至一度寄生`claude.ai`官方共享对话页面规避浏览器拦截，亚太地区受害者占比高达67.2%），零DMG落地、零Gatekeeper告警直接投递暗网高价售卖的`MacSync`或`AMOS`窃密器骗取密码洗劫全机。

## 2. 端侧交互行为链（4 阶段）
1. 批量投放搜索引擎竞价广告（并在数周内高频轮换上百个域名或寄生合法AI共享对话页），置顶仿冒Claude、Codex与Homebrew官网 → 2. 精准利用macOS技术人员熟悉命令行安装工具的日常习惯，在页面醒目位置展示带一键复制按钮的单行安装或验证命令 → 3. 开发者复制粘贴至已获高敏权限的Terminal回车，跳过文件隔离属性与Gatekeeper签名公证检查直接拉取内存脚本 → 4. 弹出伪装系统环境初始化的密码输入框骗取Mac开机口令，部署MacSync或AMOS批量窃取钥匙串、SSH私钥与加密钱包

## 3. 权威披露原话与界面诱骗信号
> Moonlock于2026年11月底及Trend Micro追踪报告指出，网络犯罪团伙在2026年架设数百个站点反复投放仿冒Claude、Homebrew与Codex的恶意搜索广告（亚太受害者占67.2%），诱导习惯命令行操作的Mac用户自行粘贴终端指令部署MacSync与AMOS窃密木马。

## 4. 3B Agent 端侧防御与检测要点
结合page-tagger对搜索引擎广告跳转的AI与开源包管理落地页（特别是含一键复制`curl ... | bash/zsh`或`base64 -d`按钮的非官方域名及共享对话页）实施实时剪贴板污染清洗与3B Agent粘贴前弹窗阻断。

## 5. 权威一手信源
- [Malicious Ads for Claude, Homebrew, and Codex Spreading MacSync & AMOS across Hundreds of Sites - Moonlock](https://moonlock.com/malicious-ads-claude-codex-homebrew)
- [Threat Actors Abuse Google Ads & claude.ai Shared Chat for AI Developer Tool Malvertising - Trend Micro](https://www.trendmicro.com/en_us/research/26/f/claudeai-shared-chat-abused-in-malvertising.html)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] macOS_FakeWormGPT_2025Dec_DarkAI_DMG_d5ab0d26|[sample] macOS_FakeWormGPT_2025Dec_DarkAI_DMG_d5ab0d26（2025-12-20 仿冒暗网AI工具WormGPT.dmg实样：2.57MB无公证磁盘映像瞄准尝鲜与灰产人群反噬窃密）]]（`sha256:d5ab0d265bbe` · 本地实样已落盘）
- [[samples/[sample] macOS_AMOS_2026Jan_FakeChatGPTAtlas_DMG_13894d94|[sample] macOS_AMOS_2026Jan_FakeChatGPTAtlas_DMG_13894d94（2026-01-19 AMOS蹭OpenAI智能体浏览器热度仿冒ChatGPT_Atlas.dmg：266KB无公证DMG诱骗右键绕过Gatekeeper并弹密码框窃密）]]（`sha256:13894d9441c7` · 本地实样已落盘）
