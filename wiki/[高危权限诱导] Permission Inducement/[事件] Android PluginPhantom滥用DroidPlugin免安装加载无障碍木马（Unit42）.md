# [事件] Android PluginPhantom滥用DroidPlugin免安装加载无障碍木马（Unit42）

> **所属分类**：`[高危权限诱导] Permission Inducement` ｜ **平台**：Android ｜ **细分缺口**：A1/A2 PluginPhantom 滥用 DroidPlugin 免安装动态加载无障碍窃密插件  
> **漏洞/事件标识**：`Unit 42 — PluginPhantom (DroidPlugin Android Trojan)` ｜ **公开日期**：2016-11-15 ｜ **采集批次**：`Hop 233A`（`v9.3.5`）

## 1. 核心机制与权限边界绕过分析
Unit 42 披露 **PluginPhantom** 模块化 Android 木马：通过滥用开源插件化框架 `DroidPlugin`，将键盘记录（基于无障碍服务）、截屏、录音、短信拦截与定位窃取等恶意功能拆分为内置/动态加载插件，无需触发系统二次 APK 安装界面即可在宿主进程中运行完整恶意功能以绕过静态审查。

## 2. 界面诱骗与交互利用面（§0）
用户仅安装单一表面合规的宿主应用并授予基础/无障碍权限，后续所有高危窃密模块均通过插件化机制无安装弹窗热加载。

## 3. 端侧行为序列
1. 受害者安装携带合规外壳的宿主应用并按引导授予无障碍及其他敏感权限。
2. 宿主应用借 `DroidPlugin` 框架动态加载内嵌或远程下发的恶意功能插件，跳过系统安装器提示。
3. 恶意插件复用宿主已获权限持续记录键盘输入、截取屏幕、录音并窃取短信与文件。

## 4. 典型诱骗话术 / 弹窗主体伪造特征
> 以单一正常工具应用完成初始授权后，后台免安装弹窗静默加载全套间谍功能模块。

## 5. 四层协同防御矩阵（SCHEMA v2.3）
| 防御层 | 检测与拦截策略 |
| :--- | :--- |
| **SG（系统守卫）** | 限制非官方渠道应用动态加载未签名外部 DEX/APK 插件并加强运行期权限行为审计。 |
| **HSDR（端侧检测响应）** | 监测宿主应用从私有资源或外部路径通过插件框架加载含无障碍监听与音视频采集逻辑的动态模块。 |
| **page-tagger（界面识别）** | 识别初始功能极简却在首次启动即强制诱导开启无障碍服务的可疑工具类外壳应用。 |
| **3B Agent（端侧智能体）** | 发现宿主应用动态加载高危间谍插件并触发屏幕截取或键盘记录时立即阻断并隔离。 |

## 6. 一手来源与溯源证据
- [Unit 42 — PluginPhantom: New Android Trojan Abuses DroidPlugin Framework](https://unit42.paloaltonetworks.com/unit42-pluginphantom-new-android-trojan-abuses-droidplugin-framework/?pdf=print&lg=en&_wpnonce=1c1e6e5cb3)
