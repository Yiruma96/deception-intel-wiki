---
title: "[事件] OSX.CreativeUpdate劫持知名软件站替换Firefox与OnyX磁盘映像诱导拖入运行掩护后台挖矿案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2018-02"
hop: "Hop-86B"
ui_self_check: "受害者在老牌软件门户MacUpdate点击下载Firefox或OnyX维护工具磁盘映像，按常规向导拖入Applications双击后正常弹出原版软件窗口但风扇狂转后台挖矿。"
---

# [事件] OSX.CreativeUpdate劫持知名软件站替换Firefox与OnyX磁盘映像诱导拖入运行掩护后台挖矿案

## 0. §四.4 界面诱骗一句话自检
> 受害者在老牌软件门户MacUpdate点击下载Firefox或OnyX维护工具磁盘映像，按常规向导拖入Applications双击后正常弹出原版软件窗口但风扇狂转后台挖矿。

## 1. 事件摘要与核心载体
黑客入侵知名Mac软件聚合站MacUpdate篡改Firefox、OnyX与Deeper官方下载链接，分发使用Platypus封装的重打包磁盘映像（OSX.CreativeUpdate）；用户按与正版完全一致的挂载向导将应用拖入Applications文件夹双击启动时，外层脚本先正常拉起内嵌的正版Firefox或OnyX诱饵窗口欺骗用户，同时在后台静默下载部署门罗币CPU挖矿程序。

## 2. 端侧交互行为链（4 阶段）
1. 入侵MacUpdate软件详情页将Firefox、OnyX与Deeper下载按钮篡改指向仿冒CDN域名 → 2. 用户下载逼真磁盘映像并按标准向导将Platypus封装的木马化应用拖入Applications → 3. 双击启动时内嵌脚本立即打开捆绑的正版Firefox或OnyX主界面消除用户异常感知 → 4. 后台静默拉取配置持久化门罗币挖矿进程长效消耗终端CPU算力

## 3. 权威披露原话与界面诱骗信号
> The malware was spread via a hack of the MacUpdate site distributing maliciously-modified copies of Firefox, OnyX, and Deeper in convincing disk image files, opening a decoy copy of the original app while installing a cryptominer in the background.

## 4. 3B Agent 端侧防御与检测要点
通过SG + HSDR检测Platypus脚本封装器包裹知名已签名桌面应用并在启动正版子进程同时后台拉取未签名挖矿二进制文件的寄生模式。

## 5. 权威一手信源
- [New Mac cryptominer OSX.CreativeUpdate distributed via a MacUpdate hack](https://www.malwarebytes.com/blog/news/2018/02/new-mac-cryptominer-distributed-via-a-macupdate-hack)

---

### 实测在野样本逆向剖析（直接挂载）

- [`[sample] CreativeUpdate_Qt_M1B-03.md`](./samples/%5Bsample%5D%20CreativeUpdate_Qt_M1B-03.md) — 67 MB Qt5 自绘框架实测样本（盗用 `org.mozilla.firefox` 开启 `LSUIElement=true` + 嵌套冒充系统 Spotlight `mdworker` 无签名 Qt5 后门）
