# [APT] Storm Cloud组织投递伪装日常工作应用的Gimmick木马利用云盘通道窃密案

* **攻击类型**：APT 跨平台定向间谍植入（工作场景应用伪装诱骗运行 / 基于公共云盘的异步 C2 窃密）
* **活跃时间与地区**：2021 年末发现入侵（Volexity 于 2022 年 3 月 22 日公开披露；Apple 于 2022 年 3 月 17 日推送 XProtect/MRT 规则，Jamf Protect 于 2022 年 3 月 17 日告警、3 月 22 日阻断） · 亚洲地区企业与机构（攻击组织 Storm Cloud 为长期针对亚洲机构开展间谍活动的威胁行为体） · 涉案孤立取证终端为一台运行 macOS 11.6 (Big Sur) 的 MacBook Pro（此前 Volexity 亦多次监测到 Windows 变种）
* **涉事软件与样本**：
  * **攻击组织与家族**：Storm Cloud 组织 · GIMMICK 木马（macOS 版基于 Objective-C 编写；Windows 版包含 .NET 与 Delphi 变种）
  * **伪装方式**：样本文件名与安装路径针对具体受害主机定制，模仿目标员工日常工作高频启动的应用程序与岗位职能路径
  * **C2 通道与基础设施**：利用公共云存储平台（如 Google Drive）配合 OAuth2 凭据及 `https://oauth2.googleapis.com/token`（Scope：`https://www.googleapis.com/auth/drive`）充当文件队列型 C2；并在受害主机伴随运行 `frp`（fast reverse proxy）进行内网端口扫描
  * **持久化路径与规则标识**：`/Users/<username>/Library/LaunchAgents/com./[applicationname].va.plist`（示例标签）；Apple XProtect 2158 版本检测规则 `MACOS.efb903b`
  * **样本哈希（SHA-1）**：`fe3a3e65b86d2b07654f9a6104c8cb392c88b7e8`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：定向画像与岗位应用伪装定制

* **行为序列与强迫交互**：
  1. Storm Cloud 针对亚洲目标机构的特定受害员工定制投递 macOS 版 GIMMICK 植入物。
  2. 攻击者将恶意二进制文件名及其部署路径（`/Users/<username>/Library/Preferences/[pathto/binary]`）设置为高度贴合受害者具体岗位职能的名称，刻意伪装成受害者日常工作中经常启动的合法应用程序，以降低用户及安全人员在桌面或目录界面中点击、排查时的警觉性。
* **真实诱骗原话 / 界面文案**：
  * **【原文转述话术】**：Volexity 取证报告明确指出，该样本的文件名与安装路径针对受害者系统唯一定制，专门配置为融入目标员工的日常工作职能（`"The file name and install path were unique to the victim system and had been configured in a manner designed to blend in with job functions of the user"`），并模仿受害者经常主动启动的应用程序。

#### 阶段 2：诱导用户直接启动与 LaunchAgent 持久化驻留

* **行为序列与强迫交互**：
  1. 当受害用户在当前会话中直接启动该伪装应用程序（而非以系统守护进程方式启动）时，GIMMICK 会自动进入持久化安装流程。
  2. 木马向 `/Users/<username>/Library/LaunchAgents` 目录写入定制化的属性列表文件（`.plist`），设置 `RunAtLoad=true` 与 `StartInterval=30`，从而在用户级权限下获得开机及每 30 秒周期性拉起驻留能力（Windows 变种本身不具备自建持久化能力）。
  3. 如需移除自身，该程序支持通过命令行传入 `"uninstall"` 参数，清除植入物及相关文件并终止进程。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段弹窗或交互提示文字。

#### 阶段 3：解密内置 OAuth2 凭据与工作日节律回连

* **行为序列与强迫交互**：
  1. 初始化阶段，GIMMICK 通过循环加法算法（rotating addition algorithm）依次解码三段核心数据：Google Drive OAuth2 认证 JSON 凭据、32 字节 AES 密钥种子字符串及 200 字节二进制配置块。
  2. 恶意程序从配置块开头读取工作时段字符串（如 `"1-2-3-4-5::00-23"`），限制仅在周一至周五（工作日的 00:00 至 23:00）通过 Google Drive API 建立 C2 通信，在非工作时间保持静默，以混入目标企业正常的办公云盘流量中规避网络监测。
  3. 植入物使用苹果硬件 UUID（Hardware UUID）在攻击者控制的 Google Drive 中建立对应主机目录（Windows 变种则生成唯一 GUID），并由 `SendBaseinfoQueue` 定时采集硬件 UUID、`eth0` MAC 地址、CPU 型号与操作系统版本作为心跳信息回传。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体界面话术。

![阶段 3 实景（报告原图）：GIMMICK 初始化解码出的 Google Drive OAuth2 认证凭据 JSON 结构](../../assets/report_screenshots/p1_perm/www-volexity-com-427f2394d8_dec140b1.png)

#### 阶段 4：基于云盘目录队列的异步远控与数据窃密

* **行为序列与强迫交互**：
  1. 攻击者将 AES 加密的指令文件上传至 Google Drive 对应主机的 UUID 目录下，并借助苹果 Grand Central Dispatch（GCD）多线程队列与本地 `MGD` 目录流水线（`l` -> `ls` -> `d` -> `ds` -> `u`）异步完成指令列表拉取、加密指令下载、AES 解密执行、结果回传及云盘回收站清理。
  2. 恶意程序支持执行远程 Shell 命令并回传输出（`CMDType=3`）、上传指定敏感文件至 C2（`CMDType=1`）、下载远端载荷到指定路径（`CMDType=2`）以及动态修改心跳与工作日通信策略（`CMDType=4/5/6`）。
  3. 在此次入侵事件中，Volexity 通过网络监控发现受害 MacBook Pro 上同时运行了反向代理工具 `frp`（fast reverse proxy）并随后发起了内网端口扫描；最终通过 `Surge Collect` 提取内存与磁盘文件定位 GIMMICK，并协同 Apple 推送 XProtect（规则 `MACOS.efb903b`）与 MRT 签名予以清除。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体界面话术。

![阶段 4 实景（报告原图）：GIMMICK 依托 Google Drive 与 GCD 队列的 7 步异步命令执行流程](../../assets/report_screenshots/p1_perm/www-volexity-com-427f2394d8_a6b3fced.png)

---

### 真实样本静态逆向与代码对抗特征

* **用户级 LaunchAgent 持久化模板**：
  当 GIMMICK 由用户直接启动时，向 `/Users/<username>/Library/LaunchAgents` 写入如下 `.plist` 配置（二进制路径与文件名随受害者岗位定制）：
```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
  <key>Label</key>
  <string>com./[applicationname].va.plist</string>
  <key>ProgramArguments</key>
  <array>
    <string>/Users/#####/Library/Preferences/[pathto/binary]</string>
  </array>
  <key>RunAtLoad</key>
  <true/>
  <key>StartInterval</key>
  <integer>30</integer>
  <key>ThrottleInterval</key>
  <integer>2</integer>
  <key>WorkingDirectory</key>
  <string>/Users/<removed>/Library/Preferences/[applicationname]</string>
</dict>
</plist>
```
* **加解密与配置解析机制**：
  * 第 1 轮解码产出包含 `token`、`expire`、`clientid`、`refresh_token`、`token_uri`（`https://oauth2.googleapis.com/token`）、`scopes`（`https://www.googleapis.com/auth/drive`）与 `client_secret` 的 Google Drive OAuth2 凭据 JSON。
  * 第 2 轮解码产出 32 字节字符串 `"943c3743f72f06e58e60fa147481db83"`，每两字符转换为数值字节写入缓冲区，作为调用 `CCCrypt()` 时的 AES 加解密密钥。
  * 第 3 轮原地解码生成 200 字节二进制配置块，首段包含工作日历与活跃时间窗口（如 `"1-2-3-4-5::00-23"`，其中 `0` 代表周日）。
* **Objective-C 核心类与异步调度架构**：
  * **三大核心类**：`DriveManager`（管理 Google Drive 与代理会话、维护云盘目录内存映射、锁同步与上传下载）、`FileManager`（管理应用主 bundle 根目录下 `MGD` 工作目录树：`tmp`、`c`、`e`、`p`、`u`、`d`、`ds`、`df`、`l`、`ls`、`lf`）、`GCDTimerManager`（管理 GCD 调度定时器与工作时段控制）。
  * **核心 GCD 调度队列**：`SendBaseinfoQueue`、`list_request_queue`、`fileListQueue`、`ls_cmd_queue`、`DriveDownQueue`、`ReadCmdQueue`、`CredsCheck`、`DriveClearTrashQueue`、`DriveUploadQueue`、`DriveFailUploadQueue`。
  * **JSON 指令与回传结构**：指令解密后包含 `CMDType`（`0` 上报基础信息、`1` 上传文件、`2` 下载文件、`3` 执行 Shell 命令、`4` 设置云盘轮询间隔、`5` 设置心跳间隔、`6` 覆写工作时段）、`content`、`params`、`savepath`；回传结果 JSON 额外携带设备硬件 UUID 字段 `uuid`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Storm Cloud on the Horizon: GIMMICK Malware Strikes at macOS - Volexity](https://www.volexity.com/blog/2022/03/22/storm-cloud-on-the-horizon-gimmick-malware-strikes-at-macos)
  * [New macOS malware Gimmick detected and protected against - Jamf](https://www.jamf.com/blog/jamf-gimmick-malware-pulling-strings-macos)
