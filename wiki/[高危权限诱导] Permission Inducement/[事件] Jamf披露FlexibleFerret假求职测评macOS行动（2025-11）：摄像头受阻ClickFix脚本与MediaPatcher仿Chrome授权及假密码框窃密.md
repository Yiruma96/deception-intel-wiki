# [事件] Jamf披露FlexibleFerret假求职测评macOS行动（2025-11）：摄像头受阻ClickFix脚本与MediaPatcher仿Chrome授权及假密码框窃密

- **追踪批次**：`Hop-160B`
- **涉及地区**：全球
- **披露/更新时间**：2025-11
- **§0 准入自检**：Jamf Threat Labs 2025-11-25一手分析拆解朝鲜Contagious Interview关联FlexibleFerret macOS行动：假招聘测评网站（evaluza[.]com、proficiencycert[.]com）谎称摄像头/麦克风被拦诱导终端运行curl下载macpatch.sh，落地临时签名MediaPatcher.app，先弹假Chrome摄像头授权框再弹仿Chrome系统密码框回传Dropbox（M1+M3+M4）。

## 1. 机制与诱骗面综述

依据Jamf Threat Labs 2025年11月25日发布的《FlexibleFerret: macOS Malware Deploys in Fake Job Scams》报告：攻击者在LinkedIn定向接触求职者并导流至高仿真招聘测评站（如`evaluza[.]com`与`proficiencycert[.]com`的“Blockchain Capital Operations Manager”测评页）。在要求求职者录制自我介绍视频时，页面故意报错称“摄像头或麦克风权限被阻止”，并给出一段看似官方排障的macOS终端`curl`命令。执行后脚本落地`/var/tmp/macpatch.sh`并投放临时签名（ad-hoc signed）的`MediaPatcher.app`——该伪装程序极具心理欺骗性，先弹出**高仿真假Chrome摄像头授权提示框**以契合“修摄像头”预期，紧接着顺势弹出**仿Chrome样式密码输入框**，将受害者输入的明文密码通过拼接域名直接POST上传至攻击者Dropbox账户，并解压Golang后门`CDrivers`持久化。

## 2. 端侧四阶段交互链

1. 求职者在LinkedIn受邀进入假招聘测评网站填写履历，进入“录制自我介绍视频”步骤时页面故意触发“摄像头/麦克风权限被阻断”故障提示 → 2. 网页给出“一键修复摄像头驱动”的macOS终端`curl`命令，诱导受害者粘贴执行，后台静默下载运行`/var/tmp/macpatch.sh` → 3. 临时签名的`MediaPatcher.app`启动后，先弹出仿Chrome摄像头访问确认框建立心理一致性，随即弹出仿Chrome风格密码框索要系统密码 → 4. 受害者键入密码即被实时上传至`content.dropboxapi.com/2/files/upload`，同时`/var/tmp/CDrivers.zip`解压落地Golang持久化后门

## 3. 核心要点提炼

> FlexibleFerret的“假面试摄像头故障ClickFix → 假Chrome摄像头提示建立信任 → 仿Chrome密码框窃密”堪称情境一致性极高的M1/M3/M4三联社工教科书案例。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

macOS端侧page-tagger与3B Agent应对任何网页视频面试/测评页宣称“摄像头/麦克风被阻止需在终端执行`curl`命令修复”的话术触发最高级拦截；HSDR需拦截临时签名应用（如`MediaPatcher.app`）模仿Chrome样式绘制密码框及向Dropbox API外传凭据的行为链。

## 5. 一手验证来源

- [FlexibleFerret: macOS Malware Deploys in Fake Job Scams - Jamf](https://www.jamf.com/blog/flexibleferret-malware-continues-to-adapt/)
