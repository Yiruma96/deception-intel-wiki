---
title: "[事件] OBTS v3（Sarah Edwards）《Exploring macOS with APOLLO》构建TCC.db、QuarantineEventsV2、ExecPolicy与knowledgeC取证关联图谱"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2020-03"
hop: "Hop-140B"
ui_self_check: "Sarah Edwards在OBTS v3系统梳理macOS核心端侧取证SQLite数据库关联体系——涵盖用户/系统双级TCC.db、QuarantineEventsV2下载隔离日志、ExecPolicy执行策略、KextPolicy与knowledgeC前台应用轨迹。"
---

# [事件] OBTS v3（Sarah Edwards）《Exploring macOS with APOLLO》构建TCC.db、QuarantineEventsV2、ExecPolicy与knowledgeC取证关联图谱

## 0. §四.4 界面诱骗一句话自检
> Sarah Edwards在OBTS v3系统梳理macOS核心端侧取证SQLite数据库关联体系——涵盖用户/系统双级TCC.db、QuarantineEventsV2下载隔离日志、ExecPolicy执行策略、KextPolicy与knowledgeC前台应用轨迹。

## 1. 事件摘要与核心载体
知名macOS数字取证专家Sarah Edwards在Objective by the Sea v3发表演讲《Exploring macOS with APOLLO》，开源并详解了整合200余个SQL关联模块的macOS端侧取证框架APOLLO（及对应Android取证体系ALEAPP）：围绕端侧诱骗与高危权限追溯，报告完整列出必须联动关联的核心原生数据库——用户级与系统级TCC.db（还原隐私授权审批时间线）、com.apple.LaunchServices.QuarantineEventsV2（追踪外部恶意DMG/PKG下载来源URL与应用）、ExecPolicy与KextPolicy（还原首次执行扫描与扩展加载记录）、knowledgeC.db与CurrentPowerlog（还原假密码框或诱骗发生瞬间的前台活跃App与锁屏状态）及netusage.sqlite。

## 2. 端侧交互行为链（4 阶段）
1. 攻击者通过浏览器下载、假DMG安装或ClickFix终端粘贴诱导macOS用户完成恶意载荷落地与TCC授权 → 2. 系统底层自动在QuarantineEventsV2、用户/系统级TCC.db、ExecPolicy与knowledgeC.db中留下多维时间戳证据 → 3. 端侧取证与HSDR按APOLLO关联模型跨库对齐“下载来源URL→首次执行策略→前台活跃弹窗→TCC授权写入→网络外联”完整证据链 → 4. 精准复现诱导交互全过程并定位隐蔽持久化组件

## 3. 权威披露核心信号与界面诱骗机制
> OBTS v3 APOLLO框架将TCC.db、QuarantineEventsV2、ExecPolicy、KextPolicy与knowledgeC.db纳入统一时间轴关联，构成macOS权限诱导取证的黄金标准。

## 4. 3B Agent 端侧防御与检测要点
端侧HSDR与应急溯源工具应常态化关联QuarantineEventsV2下载源、ExecPolicy执行记录与TCC.db授权变更时间轴，实现诱骗落地到越权放行的闭环取证。

## 5. 权威一手信源
- [Exploring macOS with APOLLO (TCC/Quarantine/ExecPolicy Forensics) - OBTS v3](https://objectivebythesea.org/v3/talks/OBTS_v3_sEdwards.pdf)
