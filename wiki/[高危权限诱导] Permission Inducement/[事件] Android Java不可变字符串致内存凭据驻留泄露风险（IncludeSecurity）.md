# [事件] Android Java不可变字符串致内存凭据驻留泄露风险（IncludeSecurity）

> **所属分类**：`[高危权限诱导] Permission Inducement` ｜ **平台**：Android ｜ **细分缺口**：A2 Android Java 不可变 `String` 致敏感口令与密钥在进程堆内存长期驻留风险  
> **漏洞/事件标识**：`Include Security — Immutable Strings in Java on Android` ｜ **公开日期**：2025-11-11 ｜ **采集批次**：`Hop 238A`（`v9.6.0`）

## 1. 核心机制与权限边界绕过分析
Include Security 剖析 Android（Java/Kotlin）应用开发中使用不可变 `String` 存放密码、密钥与认证凭据的底层安全隐患：由于 `String` 对象在内存中无法被主动覆写清零，会持续驻留于堆内存或字符串常量池直至垃圾回收，使具备调试或提权能力的恶意组件可通过内存转储直接提取明文凭据。

## 2. 界面诱骗与交互利用面（§0）
即便用户在正规安全应用登录界面完成输入并退出登录，明文口令仍可能滞留于进程内存等待后渗透提取。

## 3. 端侧行为序列
1. 用户在存在内存敏感数据管理缺陷的 Android 金融或认证应用中输入明文密码。
2. 应用将口令保存在不可变 `String` 对象中，使用完毕后无法即时覆写擦除。
3. 恶意提权载荷或异常调试工具转储目标进程堆内存，直接还原滞留的明文密码或密钥。

## 4. 典型诱骗话术 / 弹窗主体伪造特征
> 无前台异常界面，常作为终端遭 Root/调试提权后的静默凭据提取环节。

## 5. 四层协同防御矩阵（SCHEMA v2.3）
| 防御层 | 检测与拦截策略 |
| :--- | :--- |
| **SG（系统守卫）** | 高敏 Android 应用应使用可变 `char[]`/`byte[]` 数组承载口令与密钥并在使用完毕后立即显式清零，同时关闭生产包调试标志。 |
| **HSDR（端侧检测响应）** | 监测异常进程尝试对金融、密码管理或企业认证应用执行内存转储（`ptrace`/堆 Dump）。 |
| **page-tagger（界面识别）** | 对引导开启 USB/无线调试以配合所谓“性能检测/内存清理”工具的社工引导页进行风险预警。 |
| **3B Agent（端侧智能体）** | 阻断非系统调试器对高敏应用进程执行内存读取与转储操作。 |

## 6. 一手来源与溯源证据
- [Include Security (2025-11-11) — Immutable Strings in Java: Are Your Secrets Still Safe?](https://blog.includesecurity.com/2025/11/immutable-strings-in-java-are-your-secrets-still-safe/)
