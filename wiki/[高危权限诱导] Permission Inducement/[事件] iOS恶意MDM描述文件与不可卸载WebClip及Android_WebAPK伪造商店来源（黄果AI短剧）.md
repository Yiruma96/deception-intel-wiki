# [事件] iOS 恶意 MDM 描述文件与不可卸载 WebClip 及 Android WebAPK 伪造商店来源（黄果AI短剧 / GoldPickaxe.iOS）

* **攻击类型**：高危权限诱导
* **活跃时间与地区**：2024–2026 · 中国大陆、港澳台及亚太地区（iOS 与 Android 免商店审核封装载体）
* **涉事软件与样本**：iOS 受管桌面书签 `com.apple.webClip.managed`（如仿冒短剧盘 `黄果AI短剧`）、`GoldFactory` 恶意 MDM 配置描述文件 `.mobileconfig`（`4571f8c8...`）及滥用 Chrome 打包机制伪造安装源的 `Android/Spy.Banker.CIC`（`WebAPK`）

### 攻击链路还原（行为序列 × 真实话术）

| 阶段 | 行为序列与强迫交互模式 | 真实诱骗原话 / 话术类型 |
| :--- | :--- | :--- |
| **1. 接触/引流** | 短视频广告、色情/短剧引流页或假冒政务客服针对无法直接侧载 APK 的 iPhone 用户及开启商店来源校验的 Android 用户，推送「官方轻量版 / iOS 专属安全描述文件」下载链接。 | — |
| **2. 诱导进入/下载** | **iOS 支线**：诱导下载 `.mobileconfig` 描述文件，分步图文引导用户进入「设置 → 已下载描述文件 → 安装」输入锁屏密码完成配置安装。<br>**Android 支线**：诱导在 Chrome 浏览器点击「安装应用」，触发系统合法生成 `WebAPK` 桌面壳。 | — |
| **3. 端内强迫交互** | iOS 恶意 `WebClip` 配置开启 `FullScreen=true`（彻底隐藏浏览器地址栏伪装原生 App）与 `IsRemovable=false`（长按桌面图标无删除按钮，强行锁死在主屏幕无法常规卸载）；恶意 MDM 进一步接管流量代理与短信过滤扩展。Android `WebAPK` 则因由正版 Chrome 编译安装，在系统包管理记录中呈现出合法浏览器安装源特征，绕过常规未知来源侧载警告。 | **【全屏去地址栏与禁止桌面删除强迫驻留】**<br>利用受管 WebClip 隐藏一切网页特征并剥夺桌面长按卸载入口，制造原生官方应用假象。 |
| **4. 盗刷/收割** | 全屏套壳内无缝加载高仿银行密码框、短剧认购充值台或诱导录制人脸活体视频盗刷资金。 | — |

### 汇聚信源与样本
* [ESET Research: Be careful what you PWish for — Phishing in PWA and WebAPK applications (2024)](https://www.eset.com/blog/en/research/be-careful-what-you-pwish-for-phishing-in-pwa-applications/)
* [Group-IB: GoldFactory iOS MDM & Mobileconfig Banking Trojan Campaign Analysis (2024/2025)](https://www.group-ib.com/blog/turning-apps-into-gold/)
* [Gertech 資安研究：假冒红果/黄果短剧之 Android 与 iOS 免签封装木马剖析 (2025/2026)](https://gertech.com.tw/insights/bankapp-spy-short-drama-android-hongguo)
