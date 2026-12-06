---
title: "[事件] AndroidOS_KeepSpy调试证书间谍木马与Rokarolla字库藏DEX双案例：抢占默认短信包及135条指令全链路接管通知与通话案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-09"
hop: "Hop-109A"
ui_self_check: "伪装TikTok或通讯增强工具的应用启动后解密伪字体文件释放4MB核心载荷，诱导接管系统默认短信包（Default SMS）与通知访问权，通过135项指令标签同步掌控覆盖层、WAP推送与通话交互。"
---

# [事件] AndroidOS_KeepSpy调试证书间谍木马与Rokarolla字库藏DEX双案例：抢占默认短信包及135条指令全链路接管通知与通话案

## 0. §四.4 界面诱骗一句话自检
> 伪装TikTok或通讯增强工具的应用启动后解密伪字体文件释放4MB核心载荷，诱导接管系统默认短信包（Default SMS）与通知访问权，通过135项指令标签同步掌控覆盖层、WAP推送与通话交互。

## 1. 事件摘要与核心载体
综合 Trend Micro 披露的 `AndroidOS_KeepSpy.NGPCA` 与 Dark Atlas 对伪装 `TikTok`（`com.eje.clx`）银行木马构建版的字节级拆解，展现了恶意软件围绕默认短信包替换（`Get and Replace Default SMS Package`）、通知监听与伪 VNC 截屏的紧凑工程化实现。`KeepSpy` 使用调试证书签名并混淆包名，启动后主动查询并诱导将自身替换为系统默认短信应用以独占收发短信与枚举全机账户；而伪装 `TikTok` 的构建版则将 `4.08 MB` 二阶段 `DEX 039` 经密钥 `oNG` 的 RC4 变换藏匿为 `page/moAajk.ttf` 字体文件，注入后通过常驻前台服务轮询 `/heartbeat.php`，利用 **`135` 个字面指令标签**统筹调度动态 HTML 覆盖层、界面树采集、通知状态窃取（`Notification Access`）、短信与 WAP Push 拦截及通话控制。

## 2. 端侧交互行为链（4 阶段）
1. **L0 热门短视频与通讯工具伪装侧载**：以 `TikTok` 图标标签或实用工具名义诱导安装畸形头结构或调试签名的外层壳 APK。
2. **L1 字体资源RC4解密注入大体积DEX**：应用入口类读取伪装成 `.ttf` 字体的加密资源还原出 `4MB+` 主载荷 DEX 并拉起黏性前台服务（Sticky Foreground Service）。
3. **L2 默认短信包替换与通知监听索权**：向用户弹出设为默认短信应用系统框及通知使用权、无障碍设置页，接管短信、WAP Push 与全量通知流。
4. **L4 135项指令标签驱动覆盖层与伪VNC**：根据云端动态下发的受控金融包名与 HTML 映射表弹出钓鱼覆盖层，并结合高频截图实现伪 VNC 远程交互。

## 3. 权威披露原话与界面诱骗信号
> 字节级样本还原表明，攻击者将逾 4MB 的全功能银行远控 DEX 伪装为普通 TrueType 字体文件逃避静态查杀，一旦在端侧诱骗用户交出默认短信包地位与通知访问权，135 个远程指令即可在同一手机上闭环完成观察、欺骗与代操作。

## 4. 3B Agent 端侧防御与检测要点
- **SG（静态图谱）**：校验 APK 内 `.ttf`/`.otf` 资源文件的真实魔数与熵值，识别 RC4 解密生成合法 ZIP/DEX 的内存加载链及调试证书签名异常。
- **page-tagger（页面打标）**：对短视频/娱乐类应用请求替换系统默认短信应用（`ROLE_SMS`）与开启通知监听的行为直接判定为高危角色错配。
- **HSDR + 3B Agent**：拦截黏性前台服务高频心跳拉取外部 HTML 覆盖层映射表并在金融应用切入前台时瞬时弹出 WebView 的行为。

## 5. 权威一手信源
- [Rokarolla Android Banking Trojan Analysis: RC4 Font-Disguised 4MB DEX & 135-Command Notification/SMS/Call Dispatcher - Dark Atlas](https://darkatlas.io/blog/rokarolla-android-banking-trojan)
- [AndroidOS_KeepSpy.NGPCA Threat Analysis: Debug-Signed Spyware Replacing Default SMS Package - Trend Micro](https://www.trendmicro.com/vinfo/jp/threat-encyclopedia/malware/androidos_keepspy.ngpca)
