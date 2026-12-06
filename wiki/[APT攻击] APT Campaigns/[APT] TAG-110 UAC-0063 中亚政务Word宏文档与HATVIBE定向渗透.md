---
title: "[APT] TAG-110 UAC-0063 中亚政务Word宏文档与HATVIBE定向渗透"
schema_version: "2.2"
hop: "Hop-32B"
category: "[APT攻击] APT Campaigns"
is_apt: true
region: "中亚/欧亚11国"
date: "2024-09"
tactics: ["Initial Access", "Execution"]
tags:
  - "Hop-32B"
  - "APT"
---

# [APT] TAG-110 UAC-0063 中亚政务Word宏文档与HATVIBE定向渗透

## 1. 事件摘要与核心载体
TAG-110（UAC-0063）定向攻击中亚及欧亚 11 国政府、科研与外交机构，通过伪造官方公文、外交会议议程的 Word 宏文档与模板文件（`.dotm`）诱导启用宏，进而部署 HATVIBE 与 CHERRYSPY 间谍载荷。

## 2. 端侧交互行为链（4 阶段）
1. 冒充本国部委或区域合作组织发送主题贴合时政的 Word 文档/模板 → 2. 文档界面以“编码错误/受保护内容”诱导受害者点击启用宏 → 3. 宏脚本触发落地 HATVIBE 恶意组件并建立持久化 → 4. 进一步下发 CHERRYSPY 窃取本地敏感文件与通信记录。

## 3. 权威披露原话与诱骗信号
> 未在公开摘要中披露逐字公文内容（以区域外交、政务通知及科研合作文件为诱饵）。

## 4. 3B Agent 端侧防御与检测要点
默认全局禁用来自互联网的 Office 宏执行；端侧 Agent 对办公软件子进程异常拉起脚本解释器（mshta/wscript）立即阻断。

## 5. 权威一手信源
- [Recorded Future: TAG-110 Targets Asia and Europe](https://www.recordedfuture.com/research/russia-aligned-tag-110-targets-asia-and-europe)
- [Recorded Future: TAG-110 Targets Tajikistan with Macro-Enabled Docs](https://www.recordedfuture.com/research/russia-aligned-tag-110-targets-tajikistan-with-macro-enabled)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] APT_202404_UAC0050_UkrainianLegalClaim_DoubleExtChmLnk_Remcos_2e7aa640|APT 2024-04 UAC-0050（首次入库组织）乌克兰法律索赔函双扩展名 LNK Форма претензії.chm.lnk（双载荷拉取 RemcosRAT 实样）]]（`2e7aa640b2da` · `Windows` · 本地实样已落盘）
