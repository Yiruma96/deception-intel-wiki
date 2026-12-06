---
title: "[事件] OSX.KeRanger混入带合法开发者签名的Transmission官方磁盘映像绕过Gatekeeper加密勒索案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2016-03"
hop: "Hop-86A"
ui_self_check: "受害者从Transmission官网下载挂载带有效Apple开发者签名的磁盘映像拖入Applications双击，无任何Gatekeeper拦截并正常打开下载器界面，三天后弹出比特币勒索信。"
---

# [事件] OSX.KeRanger混入带合法开发者签名的Transmission官方磁盘映像绕过Gatekeeper加密勒索案

## 0. §四.4 界面诱骗一句话自检
> 受害者从Transmission官网下载挂载带有效Apple开发者签名的磁盘映像拖入Applications双击，无任何Gatekeeper拦截并正常打开下载器界面，三天后弹出比特币勒索信。

## 1. 事件摘要与核心载体
Palo Alto Unit 42披露首款实战化macOS勒索软件KeRanger入侵开源BT客户端Transmission官网，替换上线携带合法Mac应用开发证书签名的2.90版磁盘映像，直接绕过Gatekeeper安全校验；用户挂载拖入Applications启动正常软件窗口时，包内伪装成RTF文档图标的General.rtf可执行木马复制为kernel_service潜伏三天后加密全盘用户文档勒索1枚比特币。

## 2. 端侧交互行为链（4 阶段）
1. 入侵官方网站将捆绑木马且附带合法Apple开发者签名的Transmission磁盘映像替换上线 → 2. 用户下载挂载映像按标准向导拖入Applications双击启动直接通过Gatekeeper校验 → 3. 前台正常加载BT客户端主界面掩护，后台释放包内伪装RTF图标的可执行体潜伏三天 → 4. 休眠期满连接Tor网络获取公钥加密用户个人目录与时间机器备份卷并投放赎金说明

## 3. 权威披露原话与界面诱骗信号
> On March 4, we detected that the Transmission BitTorrent client installer for OS X was infected with ransomware, named KeRanger, which was signed with a valid Mac app development certificate and therefore able to bypass Apple's Gatekeeper protection.

## 4. 3B Agent 端侧防御与检测要点
除Gatekeeper签名外结合SG + HSDR对比软件包历史Developer Team ID突变，并实时阻断应用捆绑包Resources目录内伪装文档后缀的可执行Mach-O释放与批量文件加密。

## 5. 权威一手信源
- [New OS X Ransomware KeRanger Infected Transmission BitTorrent Client Installer](https://unit42.paloaltonetworks.com/new-os-x-ransomware-keranger-infected-transmission-bittorrent-client-installer/)

### 实测在野样本逆向剖析（直接挂载）
- [[[sample] OSX_KeRanger_UPXGeneralRTF_31b6adb6]] — 真实 Objective-See `KeRanger.zip` 实测恶意载荷 `General.rtf`（`31b6adb633cf`，4.26 MB 归档），藏身被入侵的知名下载工具 Transmission 合法签名 DMG 内，实为经 UPX 加壳（`upx[.]sf[.]net`）的 Mach-O 勒索二进制，潜伏 3 天后加密全盘文件。
