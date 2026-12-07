---
title: "[事件] USENIX WOOT '26（Counterfeit Art）揭示Android恶意应用结合录屏OCR与触控注入劫持备份App并覆写ART映像提权链"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-08"
hop: "Hop-129A"
ui_self_check: "攻击应用在后台结合屏幕录制OCR实时感知界面状态并动态注入触控事件，拉起高信任备份应用监听本地TCP端口，借机覆写其ART .art应用映像文件完成跨应用代码执行。"
---

# [事件] USENIX WOOT '26（Counterfeit Art）揭示Android恶意应用结合录屏OCR与触控注入劫持备份App并覆写ART映像提权链

## 0. §四.4 界面诱骗一句话自检
> 攻击应用在后台结合屏幕录制OCR实时感知界面状态并动态注入触控事件，拉起高信任备份应用监听本地TCP端口，借机覆写其ART .art应用映像文件完成跨应用代码执行。

## 1. 事件摘要与核心载体
USENIX WOOT '26论文《Exploiting Android Apps with Counterfeit Art》揭示了一条结合端侧界面自动化诱导与ART运行期映像（.art App Image）篡改的复合攻击链：攻击应用首先以常规功能获取屏幕录制与触控交互能力，随后在后台服务中持续解析录屏OCR结果以精确追踪屏幕UI状态并注入合成触控事件；借此自动拉起目标备份应用进入“新设备接收”流程（使其在本地TCP 8940端口监听FileHandler消息），攻击者随即发送伪造FileHandler报文覆写目标备份应用的.art预链接C++镜像文件，最终在目标高权上下文中触发任意逻辑接管。

## 2. 端侧交互行为链（4 阶段）
1. 恶意应用以常规辅助或工具名义诱导用户开启屏幕录制与触控交互权限 → 2. 退入后台服务后通过实时解析录屏OCR数据精准识别当前屏幕界面状态 → 3. 自动注入合成触控事件拉起预装/高信任备份应用并引导其进入新设备监听模式（开启TCP 8940端口） → 4. 向本地端口发送恶意FileHandler消息覆写备份应用.art映像文件，实现跨应用高权接管

## 3. 权威披露核心信号与界面诱骗机制
> USENIX WOOT '26实证后台恶意服务可依托录屏OCR状态感知与自动触控注入操控高权备份应用，进而覆写.art应用映像实现跨边界代码接管。

## 4. 3B Agent 端侧防御与检测要点
端侧HSDR需联动监测“录屏采集 + 合成触控注入 + 后台主动拉起系统备份/迁移类应用”的高危行为序列，并禁止非本应用进程向本地备份监听端口发送未鉴权文件写入报文。

## 5. 权威一手信源
- [Exploiting Android Apps with Counterfeit Art - USENIX WOOT '26](https://www.usenix.org/system/files/woot26-fall.pdf)
