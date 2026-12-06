---
title: "[事件] Hunt.io揭秘高仿GitHub风格Homebrew开发者下载门户：以伪多版本.dmg按钮与虚假信任徽章暗藏剪贴板curl载荷投递Odyssey与AMOS案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2025-10"
hop: "Hop-110B"
ui_self_check: "高度还原GitHub与Homebrew官方风格的“Download for macOS”页面陈列多系统版本.dmg按钮、演示视频与绿色安全信任徽章，开发者点击复制安装指令时实则将隐藏的恶意curl载荷写入剪贴板。"
---

# [事件] Hunt.io揭秘高仿GitHub风格Homebrew开发者下载门户：以伪多版本.dmg按钮与虚假信任徽章暗藏剪贴板curl载荷投递Odyssey与AMOS案

## 0. §四.4 界面诱骗一句话自检
> 高度还原GitHub与Homebrew官方风格的“Download for macOS”页面陈列多系统版本.dmg按钮、演示视频与绿色安全信任徽章，开发者点击复制安装指令时实则将隐藏的恶意curl载荷写入剪贴板。

## 1. 事件摘要与核心载体
Hunt.io 威胁情报团队深度测绘了一起专攻 macOS 开发者的品牌仿冒与剪贴板投毒行动。攻击者批量搭建像素级复刻 `Homebrew` 与 GitHub 开源主页风格的伪造软件下载门户，页面精心铺设面向不同 macOS 版本的 `.dmg` 下载按钮、真实感极强的演示视频以及伪造的“已验证安全（False Trust Badges）”绿色徽章，以此消解技术人群的戒心；当开发者点击页面上的“一键复制安装命令”或触发下载交互时，网页前端脚本暗中将混淆后的隐藏 `curl` 执行指令塞入系统剪贴板，诱使开发者粘贴至终端运行，直接跳过浏览器下载隔离机制部署 `Odyssey Stealer` 与 `AMOS` 窃取开发环境密钥、浏览器 Cookie 与数字钱包。

## 2. 端侧交互行为链（4 阶段）
1. **L0 高仿Homebrew与GitHub开源门户引流**：通过搜索广告与钓鱼链接将 Mac 开发者导向布局、配色与演示视频几可乱真的假开源工具下载站。
2. **L1 虚假安全徽章与多版本.dmg按钮建立可信度**：页面同时罗列不同 macOS 版本的 `.dmg` 选项与伪造安全认证徽章，营造正规软件分发假象。
3. **L2 剪贴板暗度陈仓注入隐藏curl载荷**：开发者点击复制安装命令时，前端 JS 将肉眼可见的常规安装语句替换为隐藏的恶意 `curl` 管道执行脚本。
4. **L4 终端执行绕过Gatekeeper投递Odyssey与AMOS**：粘贴回车后直接拉起 `Odyssey` 或 `AMOS` 窃密器，弹出密码框洗劫钥匙串、开发者凭证与加密钱包。

## 3. 权威披露原话与界面诱骗信号
> Hunt.io 指出，攻击者利用开发者对命令行快速安装工具的肌肉记忆，用 GitHub 风格排版、演示视频与虚假信任徽章包装伪造门户，借剪贴板隐匿注入 curl 载荷精准投递 Odyssey 与 AMOS。

## 4. 3B Agent 端侧防御与检测要点
- **SG（静态图谱）**：检测非 `brew.sh` / `github.com` 官方域名的页面中出现 `Homebrew` 安装模板 DOM 结构叠加 `document.execCommand('copy')` / `navigator.clipboard.writeText` 拼接混淆命令的特征。
- **page-tagger（页面打标）**：对仿冒知名开源开发工具页且页面展示命令与实际写入剪贴板内容不一致（剪贴板劫持）的站点立即标红阻断。
- **HSDR + 3B Agent**：在端侧剪贴板流入 `Terminal`/`iTerm2` 前进行可见文本与真实剪贴板内容比对，拦截含隐蔽 `curl | bash` / `base64 -d` 的投毒粘贴。

## 5. 权威一手信源
- [Odyssey Stealer & AMOS Hit macOS Developers with Fake GitHub-Style Homebrew Portals & Hidden Clipboard Curl Payloads - Hunt.io](https://hunt.io/blog/macos-odyssey-amos-malware-campaign)
