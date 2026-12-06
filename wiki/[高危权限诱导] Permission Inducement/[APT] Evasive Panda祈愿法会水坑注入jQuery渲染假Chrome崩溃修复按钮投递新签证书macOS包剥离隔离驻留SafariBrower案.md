---
title: "[APT] Evasive Panda祈愿法会水坑注入jQuery渲染假Chrome崩溃修复按钮投递新签证书macOS包剥离隔离驻留SafariBrower案"
schema_version: "2.3"
entry_type: "APT"
category: "[高危权限诱导] Permission Inducement"
region: "亚太地区（波及日本与特定宗教文化活动访问者）"
date: "2024-03"
hop: "Hop-107B"
ui_self_check: "Mac用户访问祈愿法会官方网站时页面突然被被篡改的jQuery脚本渲染成逼真的Google Chrome“Aw, Snap!”崩溃报错页，点击“Immediate Fix（立即修复）”按钮下载运行仅签发3天的Apple开发者签名安装器后，木马自动核对硬件UUID、剥离com.apple.quarantine隔离标记并伪装成拼写少个s的SafariBrower常驻。"
---

# [APT] Evasive Panda祈愿法会水坑注入jQuery渲染假Chrome崩溃修复按钮投递新签证书macOS包剥离隔离驻留SafariBrower案

## 0. §四.4 界面诱骗一句话自检
> Mac用户访问祈愿法会官方网站时页面突然被被篡改的jQuery脚本渲染成逼真的Google Chrome“Aw, Snap!”崩溃报错页，点击“Immediate Fix（立即修复）”按钮下载运行仅签发3天的Apple开发者签名安装器后，木马自动核对硬件UUID、剥离com.apple.quarantine隔离标记并伪装成拼写少个s的SafariBrower常驻。

## 1. 事件摘要与核心载体
ESET研究团队揭露APT组织`Evasive Panda`（又名Bronze Highland / Daggerfly）结合精准水坑界面欺骗与新签Apple开发者证书突破macOS防线的定向行动：攻击者攻陷大型祈愿法会官网（`kagyumonlam[.]org`）向正版`jquery.js`尾部追加混淆脚本，仅对命中目标特征的访客动态渲染高仿Google Chrome经典的**『Aw, Snap!』页面崩溃错误界面并突出显示『Immediate Fix（立即修复）』按钮**；当Mac受害者点击修复按钮后，脚本自动识别操作系统下发行动前3天刚向苹果申请签发的**真实Developer ID签名安装器**通过Gatekeeper初检；首阶段加载器拉取JSON配置核验目标Mac硬件UUID（`vernow`白名单过滤沙箱）与MD5后，使用`curl`下载二阶段载荷、**主动清除扩展文件属性抹除`com.apple.quarantine`隔离位**，并将其移入`$HOME/Library/SafariBrowser/Safari.app/Contents/MacOS/SafariBrower`（故意漏拼字母s）通过`execvp`拉起潜伏。

## 2. 端侧交互行为链（4 阶段）
1. 入侵目标群体必访官网篡改`jquery.js`，向特定访客动态渲染高仿Chrome『Aw, Snap!』崩溃报错界面与『Immediate Fix』修复按钮 → 2. 识别macOS访问者后下发使用仅签发3天的新鲜Apple开发者证书签名的首阶段安装器（绕过初始Gatekeeper拦截，后经ESET通报苹果当日吊销） → 3. 拉取JSON配置校验本机硬件UUID（`vernow`定向门控）与版本号，调用`curl`下载二阶段Mach-O并主动剥离`com.apple.quarantine`隔离扩展属性 → 4. 将载荷隐藏至`~/Library/SafariBrowser/Safari.app/Contents/MacOS/SafariBrower`仿冒系统浏览器路径静默执行

## 3. 权威披露原话与界面诱骗信号
> ESET Research深度报告披露，Evasive Panda在水坑网站jQuery库中注入伪造Chrome“Aw, Snap!”崩溃提示与“Immediate Fix”按钮，向Mac目标投递新签发Apple开发者证书签名的加载器，校验硬件UUID后清除com.apple.quarantine属性并伪装为SafariBrower执行。

## 4. 3B Agent 端侧防御与检测要点
结合page-tagger拦截网页DOM层用HTML/JS伪造浏览器内核级『Aw, Snap!』崩溃页并诱导点击下载修复包的经典水坑话术，并在端侧HSDR严禁任何进程在用户目录`~/Library/`下伪造`Safari.app`（及近似拼写`SafariBrower`）伪应用包结构。

## 5. 权威一手信源
- [Evasive Panda Leverages Monlam Festival Watering Hole Fake Chrome 'Aw, Snap!' Prompt & Signed macOS Downloader - ESET Research](https://www.welivesecurity.com/en/eset-research/evasive-panda-leverages-monlam-festival-target-tibetans/)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] macOS_202612_ClickFix_RayIdSpoof_QuarantineStrip_DotAgent_SH_3678e6c4|macOS 2026-12 实时 ClickFix 终端载荷脚本 c.sh（伪 Cloudflare ?ray-id= + xattr 剥离隔离 + /tmp/.agent 隐身驻留实样）]]（`3678e6c4d433` · `macOS` · 本地实样已落盘）
