---
title: "[事件] THost9与Hagaseca安卓远控加载器：单字节XOR解压tc9.dex隐身最近任务、克隆网银进隔离工作资料并携带暴露ADB蠕虫扩散案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-09"
hop: "Hop-112A"
ui_self_check: "诱装加壳APK后木马立即从Android最近任务栏（Recents）抹去自身界面并挂出近乎空白的通知掩护，一旦持有受保护设置授权即拉起无障碍服务，将目标银行应用克隆进隔离工作资料（Work Profile）并扫描局域网暴露ADB端口横向扩散。"
---

# [事件] THost9与Hagaseca安卓远控加载器：单字节XOR解压tc9.dex隐身最近任务、克隆网银进隔离工作资料并携带暴露ADB蠕虫扩散案

## 0. §四.4 界面诱骗一句话自检
> 诱装加壳APK后木马立即从Android最近任务栏（Recents）抹去自身界面并挂出近乎空白的通知掩护，一旦持有受保护设置授权即拉起无障碍服务，将目标银行应用克隆进隔离工作资料（Work Profile）并扫描局域网暴露ADB端口横向扩散。

## 1. 事件摘要与核心载体
Dark Atlas 披露并经 Infosecurity Magazine 报道的 `THost9`（所属更大关联家族命名为 `Hagaseca`）是一款将隐蔽加载器、受保护无障碍接管、隔离工作资料欺诈与 ADB 网络蠕虫融为一体的新型安卓远控木马。外层加壳 APK 在资源中藏匿经单字节 XOR 与 gzip 压缩的二阶段载荷 `tc9.dex`，动态加载后启动前台服务并刻意将自身 Activity 从安卓最近任务视图（`Recents`）移除，仅保留近乎空白的通知栏条目以降低受害者视觉警觉；一旦设备具备受保护设置条件即可自动启用无障碍服务控制整机界面，且可**将银行应用克隆至独立隔离的工作资料（Work Profile）**以切断系统恶意软件告警与后续金融盗刷的因果关联；其二阶段同时内嵌 `Frida` 反分析检测与 **ADB 蠕虫模块**，主动扫描网络中暴露 ADB 调试端口的邻近安卓设备实现无感自我复制安装。

## 2. 端侧交互行为链（4 阶段）
1. **L0 加壳诱饵APK侧载落地与反分析**：通过社工或第三方渠道诱导安装外层壳包，运行时校验 `Frida` 痕迹并经 XOR+gzip 解密内存加载 `tc9.dex`。
2. **L1 最近任务隐身与近空白通知常驻**：拉起前台服务同时从 `Recents` 视图移除自身界面，以极简空白通知规避受害者排查。
3. **L2 受保护无障碍自启与工作资料克隆网银**：在取得受保护设置或无障碍权限后接管界面，并将银行客户端克隆进隔离 `Work Profile` 割裂告警上下文。
4. **L4 反向Shell隧道与ADB蠕虫内网裂变**：开启文件传输、隧道与反向 Shell，同时扫描局域网开放 5555 等 ADB 端口的安卓设备自动推送安装实现横向蔓延。

## 3. 权威披露原话与界面诱骗信号
> Dark Atlas 逆向指出，THost9 不仅靠单字节 XOR+gzip 动态加载、最近任务隐身与空白通知躲避肉眼排查，更通过工作资料克隆银行应用割裂风控关联，并自带 ADB 蠕虫扫描局域网暴露终端扩散。

## 4. 3B Agent 端侧防御与检测要点
- **SG（静态图谱）**：检测资源段单字节 XOR+gzip 解密动态加载 `.dex`、清单配置 `android:excludeFromRecents="true"` 搭配空白前台通知及内置 ADB 5555 端口扫描套接字代码的 APK。
- **page-tagger（页面打标）**：监控非企业 MDM 来源应用引导创建或切入隔离 `Work Profile` 并在其中重新登录个人银行应用的异常隔离流程。
- **HSDR + 3B Agent**：默认关闭并阻断非受控网络下的无线/网络 ADB 监听端口，对未知包调用 `WRITE_SECURE_SETTINGS` 静默开启无障碍服务立即阻断告警。

## 5. 权威一手信源
- [THost9 Android RAT (Hagaseca): Packed XOR+Gzip Loader, Blank Notification, Accessibility & ADB Worm - Infosecurity Magazine](https://www.infosecurity-magazine.com/news/thost9-android-rat-packed-loader/)
- [THost9 Cloning Banking Apps Into Isolated Work Profile & MantaxOtax Surveillance-Ransomware Coverage - Infosecurity Magazine](https://www.infosecurity-magazine.com/news/mantaxotax-android-malware/)
