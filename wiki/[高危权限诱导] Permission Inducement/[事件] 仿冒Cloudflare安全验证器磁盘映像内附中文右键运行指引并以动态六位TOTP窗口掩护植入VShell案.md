---
title: "[事件] 仿冒Cloudflare安全验证器磁盘映像内附中文右键运行指引并以动态六位TOTP窗口掩护植入VShell案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "亚太与全球"
date: "2024-10"
hop: "Hop-98B"
ui_self_check: "Mac用户挂载名为Cloudflare Security Authenticator的磁盘映像，看到中文提示教其“右键点击图标选择运行”并在系统设置手动放行Gatekeeper，打开后屏幕真切显示每30秒跳动的6位动态验证码窗口，后台却已静默植入VShell远控后门。"
---

# [事件] 仿冒Cloudflare安全验证器磁盘映像内附中文右键运行指引并以动态六位TOTP窗口掩护植入VShell案

## 0. §四.4 界面诱骗一句话自检
> Mac用户挂载名为Cloudflare Security Authenticator的磁盘映像，看到中文提示教其“右键点击图标选择运行”并在系统设置手动放行Gatekeeper，打开后屏幕真切显示每30秒跳动的6位动态验证码窗口，后台却已静默植入VShell远控后门。

## 1. 事件摘要与核心载体
Kandji（Iru）威胁情报团队披露VirusTotal零检出的高迷惑性macOS多阶段诱骗样本`Cloudflare Security Authenticator`（`cloudflare-auth-tauri`）：攻击者针对企业运维与开发人员分发无签名的DMG磁盘映像，映像背景直接用中文说明诱导受害者对图标点击右键选择运行并进入“系统设置 → 隐私与安全性”手动点击允许以绕过Gatekeeper（且映像内图标并非标准`.app`捆绑包而是裸Mach-O可执行文件）；为彻底麻痹已完成手动放行的受害者，程序启动后基于Tauri框架在前台渲染出一个带有真实倒计时与每30秒自动刷新6位TOTP动态口令的仿冒Cloudflare验证器界面，而底层已静默拉起多阶段加载链驻留跨平台Go远控`VShell`。

## 2. 端侧交互行为链（4 阶段）
1. 投递零检出无签名DMG磁盘映像，挂载窗口附带中文图文说明手把手教用户右键点击`cloudflare-auth-tauri`裸Mach-O图标打开 → 2. 触发macOS未签名拦截后，进一步诱导用户前往“系统设置 → 隐私与安全性”手动点击“仍要打开”拆解Gatekeeper防线 → 3. 启动后前台弹出基于Tauri构建的逼真Cloudflare双因素认证器界面，实时滚动刷新6位TOTP验证码消除机主疑虑 → 4. 在动态验证码UI掩护下，后台静默释放二阶段加载器连接C2，在macOS终端持久化部署VShell内存远控后门

## 3. 权威披露原话与界面诱骗信号
> Kandji（Iru）逆向报告揭示，伪装Cloudflare安全验证器的无签名DMG内含裸Mach-O文件与中文操作提示，诱导用户右键打开并在系统设置手动放行Gatekeeper，运行后展示真实滚动刷新的6位TOTP验证码窗口打掩护，后台静默植入VShell多阶段后门。

## 4. 3B Agent 端侧防御与检测要点
结合SG + page-tagger对DMG磁盘映像内直接暴露裸Mach-O可执行文件（非标准`.app`目录树）且背景图含“右键打开/系统设置仍要打开”中文指引的载体实施安装前高危拦截。

## 5. 权威一手信源
- [It's About The Journey: Fake Cloudflare Authenticator DMG Guiding Gatekeeper Override to Drop VShell - Kandji (Iru)](https://www.kandji.io/blog/fake-cloudflare-authenticator)
