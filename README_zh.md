<p align="right">
  <a href="README.md">English</a> | <strong>简体中文</strong>
</p>

<p align="center">
  <a href="https://github.com/Tsukumi233/Switch2Connect/releases/latest">
    <img width="160" alt="Switch 2 Connect Modern 图标" src="resources/images/icon.png" />
  </a>
</p>

<h1 align="center">Switch 2 Connect Modern</h1>

<p align="center">
  <strong>在 Windows 10/11 电脑上畅玩任天堂 Nintendo Switch 2 Joy-Con 2、Switch 2 Pro 手柄、NSO GameCube 手柄与魔派 Mobapad M12 Pro</strong><br />
  独立维护的 Switch 2 Connect <strong>Windows 11 Fluent UI（Qt）现代界面分支</strong>，支持系统蓝牙、133Hz ESP32-S3 无线桥接与 500Hz USB 有线连接，提供 Xbox / PS4 / PS5 DualSense（音频触觉）/ Switch 2 虚拟手柄模拟、1000Hz 陀螺仪体感、<strong>保留 Switch 主机配对</strong>与原生中英双语界面。
</p>

<p align="center">
  <a href="https://github.com/Tsukumi233/Switch2Connect/releases/latest"><img src="https://img.shields.io/github/v/release/Tsukumi233/Switch2Connect?style=flat-square&color=9be1e6&labelColor=20252d" alt="最新版本"></a>
  <a href="https://github.com/Tsukumi233/Switch2Connect/releases"><img src="https://img.shields.io/github/downloads/Tsukumi233/Switch2Connect/total?style=flat-square&color=9be1e6&labelColor=20252d" alt="总下载量"></a>
  <a href="https://github.com/Tsukumi233/Switch2Connect/stargazers"><img src="https://img.shields.io/github/stars/Tsukumi233/Switch2Connect?style=flat-square&color=e4896e&labelColor=20252d" alt="GitHub Stars"></a>
  <a href="LICENSE.md"><img src="https://img.shields.io/github/license/Tsukumi233/Switch2Connect?style=flat-square&color=9be1e6&labelColor=20252d" alt="GPL-3.0 开源协议"></a>
  <br />
  <a href="#系统要求"><img src="https://img.shields.io/badge/平台-Windows%2010%2F11%20%7C%20ESP32--S3%20N16R8-4cc2ff?style=flat-square&labelColor=20252d" alt="支持平台：Windows 10/11 与 ESP32-S3 N16R8"></a>
  <a href="README.md"><img src="https://img.shields.io/badge/界面语言-简体中文%20%7C%20English-e4896e?style=flat-square&labelColor=20252d" alt="支持简体中文与英文界面"></a>
</p>

<p align="center">
  <a href="https://github.com/Tsukumi233/Switch2Connect/releases/latest"><strong>下载最新版本</strong></a>
  &nbsp;·&nbsp;
  <a href="#modern-分支亮点">分支亮点</a>
  &nbsp;·&nbsp;
  <a href="#快速上手">快速上手</a>
  &nbsp;·&nbsp;
  <a href="#支持的手柄与连接模式">兼容性总览</a>
  &nbsp;·&nbsp;
  <a href="#完整功能介绍">完整功能</a>
  &nbsp;·&nbsp;
  <a href="#esp32-s3-n16r8-使用与选购指南">ESP32-S3 指南</a>
  &nbsp;·&nbsp;
  <a href="#steam-输入推荐设置">Steam 设置</a>
  &nbsp;·&nbsp;
  <a href="#从源码运行与打包">从源码构建</a>
</p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/images/devices-dark-zh.png" />
    <source media="(prefers-color-scheme: light)" srcset="docs/images/devices-light-zh.png" />
    <img alt="Switch 2 Connect Modern 中文设备页面，展示 Switch 2 Pro 手柄、配对的 Joy-Con 2 与 NSO GameCube 手柄" src="docs/images/devices-dark-zh.png" width="960" />
  </picture>
</p>

> [!NOTE]
> **Switch 2 Connect Modern** 是基于上游 [TommyWabg/Switch2Connect](https://github.com/TommyWabg/Switch2Connect)（v3.5 核心）独立维护的现代分支，全面重构为 Qt / Windows 11 Fluent Design 桌面界面，内置简体中文支持、**保留 Switch 配对**模式以及持续的交互与性能优化。如需原版经典界面或微软商店版，请前往 [上游项目与致谢](#上游项目与致谢)。

---

## Modern 分支亮点

* **Windows 11 Fluent Design 现代界面（PySide6 / Qt）：** 采用清晰的 6 页面侧边导航（**设备 / 按键映射 / 陀螺仪 / 振动 / 配置方案 / 设置**），支持深浅色主题跟随系统、Windows DWM 主题强调色、高分屏 DPI 无损缩放、四方块 Switch 玩家指示灯、防误触滚轮保护以及全面优化的渲染性能。
* **原生简体中文与英文双语界面：** 默认自动跟随 Windows 显示语言，也可在 **设置 → 界面 → 语言** 中手动切换（重启应用后生效）。
* **保留 Switch 配对（PC / 主机无缝切换）：** 在连接已绑定 Switch 2 主机的手柄前，先开启 **设置 → 硬件 → 保留 Switch 配对**。之后通过系统蓝牙或 ESP32-S3 桥接器临时连 PC 时长按 **SYNC** 同步键即可连接，不会覆盖主机配对记录；从 PC 断开后，按下手柄任意键即可直接回连 Switch 2 主机。*（默认关闭；若之前已用常规方式连过 PC 覆盖了主机配对，请先回连一次 Switch 2 主机。）*
* **全新映射、录键与校准体验：** 自定义映射自动以强调色高亮，支持折叠分类选择器与行内一键配置按钮、紧凑键帽式组合键录制弹窗、可视化摇杆与 GameCube 扳机（`0–255` 实时读数）校准向导，以及带语义色彩的驱动健康状态指示。
* **内置 Pro 手柄 2 桌面操控方案（`Pro 2 GL Desktop`）：** 全新安装开箱即用；老配置用户可在 **配置方案 → 导入** 中导入 [Pro2-GL-Desktop.yaml](resources/profiles/Pro2-GL-Desktop.yaml) 并勾选 **保留现有配置方案**。

<details>
<summary><strong>Pro 手柄 2 桌面操控键位速查（<code>Pro 2 GL Desktop</code>）</strong></summary>

在标题栏配置方案下拉框中选择 **Pro 2 GL Desktop**（使用 ViGEmBus 模拟 Xbox 360）。按住背键 **GL** 即可切入桌面键鼠操控，松开立即回到游戏；按住背键 **GR** 启用右摇杆陀螺仪体感瞄准。

| 按键 / 摇杆 | 按住 **GL**（桌面操控层） | 正常状态（游戏层） |
| :--- | :--- | :--- |
| **左摇杆** | 移动鼠标指针 | 左摇杆 |
| **右摇杆** | 页面上下滚动 | 右摇杆 |
| **ZL / ZR** | 鼠标左键（按住可拖拽） / 右键 | 左 / 右扳机 |
| **按下右摇杆** | 鼠标中键 | 按下右摇杆 |
| **A / B** | `Enter`（回车） / `Esc` | 标准 A / B |
| **X / Y** | 复制（`Ctrl+C`） / 粘贴（`Ctrl+V`） | 标准 X / Y |
| **L / R** | 浏览器后退 / 前进 | 标准 L / R |
| **十字键** | 方向键 | 标准十字键 |
| **+ / −** | 切换窗口 / 打开屏幕键盘 | 标准 + / − |
| **截图键** | Print Screen 系统截屏 | `F12`（Steam 截图） |
| **GR** | — | 按住开启右摇杆陀螺仪瞄准 |

</details>

<details>
<summary><strong>更多中文界面截图（按键映射 / 陀螺仪 / 设置）</strong></summary>

<br />

| 按键映射与 Pro 背键配置 | 1000Hz 陀螺仪、九轴辅助与双 Joy-Con 融合 |
| :---: | :---: |
| ![按键映射页面](docs/images/mapping-dark-zh.png) | ![陀螺仪页面](docs/images/gyro-dark-zh.png) |

| 硬件、保留 Switch 配对与应用设置 |
| :---: |
| ![设置页面](docs/images/settings-dark-zh.png) |

</details>

---

## 快速上手

1. **下载程序：** 前往 [**GitHub Releases**](https://github.com/Tsukumi233/Switch2Connect/releases/latest) 下载最新的 `Switch2Connect_*.exe`（已打包全部运行环境，无需单独安装 Python）。
2. **安装虚拟手柄驱动：** 运行程序后，应用会自动检测所选驱动（**WinUHid** / **ViGEmBus** / **USBIP**）是否缺失或异常，并提供一键 **安装 / 修复** 引导（请在 Windows UAC 弹窗中允许管理员权限）。
3. **连接手柄：** 长按 Switch 2 手柄的 **SYNC（同步键）** 进入配对状态（若已配对过当前电脑或 ESP32-S3，直接按任意键唤醒即可）。
   * **注意：请勿**在 Windows 系统蓝牙设置中手动配对 Switch 2 手柄，本应用通过自动 BLE GATT 发现直连手柄。
   * 希望保留手柄与 Switch 2 主机的原有配对？请先打开 **设置 → 硬件 → 保留 Switch 配对**，再长按 **SYNC** 连接电脑。
4. **自由定制：** 在 **设备** 页面切换虚拟驱动、模拟手柄类型与 Xbox / Switch 按键布局，在左侧导航栏进一步配置按键映射、陀螺仪体感、振动反馈与分应用自动切换方案。

> [!TIP]
> 本独立分支发布的 `.exe` 未购买商业代码签名证书，首次运行时 Windows Defender SmartScreen 可能会提示“未知应用”。你可以直接审查源码，或按下方步骤[自行从源码打包](#从源码运行与打包)。

---

## 支持的手柄与连接模式

| 类别 | 支持的硬件 / 后端 | 说明 |
| :--- | :--- | :--- |
| **支持手柄** | Switch 2 Pro 手柄、Switch 2 Joy-Con 2（左/右）、NSO GameCube 手柄、魔派 Mobapad M12 Pro | Joy-Con 2 支持双柄合并、单柄拆分（竖握/横握），且支持与另一侧魔派 M12 Pro 混搭合并。 |
| **连接方式与回报率** | **系统蓝牙 LE**（Win 11 最高 **70Hz** / Win 10 上限 **20Hz**）<br />**ESP32-S3 N16R8 桥接器**（最高 **133Hz**）<br />**USB 有线连接**（Pro 2 与 NSO GameCube 最高 **500Hz**） | 蓝牙连接自动启用 Windows `ThroughputOptimized` 低延迟模式；有线模式内置 HidHide 隐藏原手柄防双输。 |
| **WinUHid 驱动** | 模拟 **Xbox One**（支持扳机振动）、**PS4（DS4）**、**PS5（DualSense）** | 同时支持虚拟 HID 键盘/鼠标输出，可绕过屏蔽标准 Win32 模拟输入的游戏。 |
| **ViGEmBus 驱动** | 模拟 **Xbox 360**、**PS4（DS4）** | 支持 UAC 授权后在应用内自动下载并安装。 |
| **USBIP 驱动** | 模拟 **Switch 1 Joy-Con / Pro**、**Switch 2 Pro 手柄**、**PS5 DualSense（含音频触觉）** | 提供 4 声道 DualSense 音频触觉播放端点与原生 Switch 2 / SDL3 HD 震动支持。 |

---

## 完整功能介绍

### 连接与硬件支持
* **保留 Switch 配对：** 通过系统蓝牙或 ESP32-S3 临时连接电脑而不覆盖手柄在 Switch 2 主机上的配对记录，断开 PC 后按键即可秒回主机。
* **Windows 10 / 11 原生蓝牙与低延迟模式：** 兼容 Windows 10（22H2 及以上，受系统驱动限制最高 20Hz）与 Windows 11（最高 70Hz），自动配置 `ThroughputOptimized` 降低 BLE 连接间隔与延迟。
* **ESP32-S3 N16R8 低延迟桥接器（133Hz）：** 内置固件管理器（**设置 → 硬件 → ESP32-S3 桥接器 → 管理固件…**），支持固件刷写/修复/擦除、BOOT/OTG 状态监测、自动识别已验证的 ESP32-S3 串口并记忆设备。
* **USB 有线手柄支持（500Hz）：** 支持 Switch 2 Pro 手柄与 NSO GameCube 手柄有线直连（自动适配 GameCube 震动接口），在 **设置 → 硬件 → 有线手柄** 中提供自动/手动扫描与 **HidHide** 一键管理。
* **魔派 Mobapad M12 Pro 支持：** 支持通过系统蓝牙与 ESP32-S3 自动识别，完整支持全部按键、摇杆、鼠标模式、陀螺仪、加速度计与震动，并可与另一侧原装 Joy-Con 2 配对合并。

### 虚拟驱动与震动触觉反馈
* **一站式驱动检测与管理：** 综合检测活动设备、驱动存储包、系统服务与运行状态，提供 WinUHid、ViGEmBus、USBIP 与 HidHide 的一键安装、修复与卸载。
* **DualSense 音频触觉反馈（USBIP PS5 模式）：** 暴露 4 声道音频播放端点，完整支持 DualSense 音频触觉、标准 PS5 震动、Xbox 震动转换，并将自适应扳机反馈转换为左右独立的 HD 震动。
* **Xbox One 脉冲扳机（WinUHid Xbox One 模式）：** 将 LT/RT 脉冲扳机力反馈实时转换为左右独立的高频 HD 震动叠加层；可在 **振动 → 扳机振动** 中调节强度、选择动态/固定频率，停止时具备 90 ms 线性衰减包络。
* **高度可定制的震动引擎：** 支持 `0–10` 震动强度、`1–10` 频率、毫秒级音画同步延迟，以及三种震动模式：
  * **Xbox 模式：** 通过动态频率缩放与高频掩蔽模拟传统双马达手感（*强度 5 + 频率 10* 接近 DualSense Edge；*强度 10 + 频率 10* 接近 Xbox 精英一代）。
  * **Switch 模式：** 直通原始 LRA HD 震动频率，还原细腻紧致的任天堂原生触感，适合主机游戏与模拟器。
  * **SDL3 原生模式（Switch 2 模拟模式）：** 直接转发 SDL3 提供的 HD 震动信号给 Pro 2 与 Joy-Con 2（不支持 NSO GameCube 手柄）。
* **手柄震动寻呼：** 每个玩家卡片均有专属震动按钮，多人本地联机时一键震动确认对应手柄。

### 体感控制、陀螺仪与磁力计
* **1000Hz 陀螺仪引擎：** **陀螺仪鼠标**与 **Joy-Con 红外鼠标**采用 1000Hz 插值循环带来丝滑无抖动体验；向第三方模拟器等外部程序转发的体感数据则采用无插值 1000Hz 实时高频发包，确保零额外延迟。
* **原生 DS4 / DualSense 体感与 Cemuhook UDP 服务器：** PS4/PS5 模式下原生输出体感数据适配 Steam 输入及原生体感游戏；同时支持在 `127.0.0.1:26760` 开启 **Cemuhook UDP** 服务，并提供 1–5 级水平（Yaw）灵敏度调节（1 级为 1:1 实转，5 级匹配初代 Joy-Con 灵敏度）。
* **应用内陀螺仪控制（鼠标 / 右摇杆 / 方向盘）：** 可将体感用于鼠标瞄准、右摇杆映射，或通过绝对倾斜角（加速度计）映射为左摇杆 X 轴实现方向盘操控。右摇杆与方向盘模式使用独立映射域，不干扰常规游戏按键。
* **九轴（磁力计辅助）与六轴模式：** 九轴模式融合陀螺仪、加速度计与磁力计有效抑制长时间偏航漂移（遇磁场干扰自动暂停修正）；六轴模式完全不受环境磁场影响并保持水平对齐。
* **进阶体感辅助功能：**
  * **摇杆辅助（Stick Assist）：** 允许右摇杆与陀螺仪瞄准协同工作。
  * **常驻开启、陀螺仪锁定、按键触发死区与灵敏度阻尼：** 支持免按键常开体感、按住/切换锁定陀螺仪、按下/松开按键时的防抖死区与延迟保持，以及按住射击/转向键时按比例降低体感灵敏度的阻尼控制。
  * **陀螺仪直通增强：** 独立提供**九轴辅助**、**水平锁定**（横滚角补偿）与平滑**软死区**滑块。
* **双 Joy-Con 陀螺仪融合（DJG）：** 双柄合并时融合左右 Joy-Con 陀螺仪数据，由**主导侧**把控方向基准、**辅助侧**在大范围甩动时提供加速（阈值 30、上限 2 倍、忽略反向运动）。支持自定义 **DJG** 快捷键（按住/切换触发），提供三种模式：**切换主导侧**、**切换陀螺仪侧**与**单侧开关**（主导侧选“无”可直接叠加双侧输入）。
* **陀螺仪与磁力计校准：** 直接在应用内完成 6 轴偏置与 9 轴磁力计校准并永久保存。

### 按键映射、Joy-Con 与配置方案
* **全按键重映射与组合键录制：** 支持重映射全部按键——包括 **GL、GR、SL_L、SL_R、SR_L、SR_R、C（聊天键）、Home、截图键** 及 **NSO GameCube 扳机按压到底开关**——以及摇杆（左/右摇杆、WASD、鼠标、滚轮）和 **Joy-Con 红外传感器**（左右独立阈值、红外鼠标灵敏度、按键与滚动）。支持录制任意键鼠/手柄组合序列，并切换 **点按（Tap）** 或 **按住（Hold）** 模式。
* **模式切换层（Mode Shift）与分模拟类型配置：** 支持按住或点按切换第二套映射层（也可随应用内陀螺仪自动触发），Xbox、PS4、PS5、Switch 2 四种模拟模式各自独立保存映射与震动设置。
* **实时切换按键布局与分家族摇杆死区：** 一键切换 **Xbox** / **Switch** 正面按键布局（含 NSO GameCube 一致化 ABXY 映射）；Pro 手柄、Joy-Con、NSO GameCube 分别独立保存左右摇杆死区（支持联动或分开设置）。
* **分配置方案的键鼠输出后端：** 每个配置方案可独立选择 **Win32 API** 或 **WinUHid 虚拟 HID** 键鼠输出（未安装 WinUHid 时自动回退至 Win32 API）。
* **强大的配置方案管理与自动切换：** 支持新建、重命名、重置、删除，以及 `.yaml` 配置文件的导入导出（可选包含手柄校准数据），提供三种无缝切换方式：
  * **按前台应用自动切换：** 为配置方案绑定一个或多个 `.exe` 程序，切到对应游戏窗口时自动生效。
  * **组合键快速切换：** 自定义触发键 + 方案快捷键组合，游戏中一键直达目标方案。
  * **自动 / 手动切方案浮层：** 支持 2 秒无操作自动切换，或呼出浮层通过摇杆/十字键直观选择。
* **Joy-Con 动态拆分/合并、竖横握记忆与左右陀螺仪选择：** 无需重启随时拆分或合并 Joy-Con，按蓝牙 MAC 地址自动记住每只单柄的竖握/横握偏好，并可自由指定合并状态下使用左侧或右侧陀螺仪。

### 桌面体验与电源管理
* **一键断开与自动断开：** 在玩家卡片菜单中随时断开单个手柄，或在 **设备** 页面设置自动断开模式（**从不 / 闲置时 / 定时**）。
* **三级节能模式：** **关闭**（最低延迟、全功能开启）、**自动**（降低闲置 CPU 占用，保留按键/体感/扫描，震动与触觉偶发延迟）、**完全节能**（仅保留基础按键/摇杆与非体感映射，连接手柄后暂停震动、体感与后台轮询）。
* **深度 Windows 集成：** 支持开机自启、启动时最小化、最小化到系统托盘、自定义关闭按钮行为（退出或隐藏到托盘）、截图键映射为 Windows 截图（`Win + PrtScn`）、窗口位置记忆以及单文件 `.exe` 绿色运行。

---

## 已知限制

* **不支持 Amiibo：** 尚未实现 NFC / Amiibo 读写功能。
* **不支持 Switch 2 Pro 手柄无线音频：** 暂不支持 Pro 手柄 2 耳机接口与麦克风的无线音频传输。
* **不支持 NSO GameCube 手柄陀螺仪：** 暂无法正确解码 NSO GameCube 手柄的陀螺仪数据。
* **NSO GameCube 手柄震动档位限制：** 硬件震动制动指令尚未明确，目前仅实现基础马达开关控制，无法区分强弱。
* **不支持 Joy-Con 2 充电握把背键：** 充电握把上的额外背键暂不支持。
* **硬件支持范围：** 本分支仅面向任天堂官方 Switch 2 系列手柄及魔派 Mobapad M12 Pro，暂无支持 Switch 1 原装手柄或其他第三方手柄的计划。
* **魔派 M12 Pro 限制：** 电量始终显示为满电，且无磁力计数据。

---

## 系统要求

* **操作系统：** Windows 10（22H2 及以上）或 **Windows 11（强烈推荐）**。
  * Windows 11 原生 BLE 轮询率最高可达 **70Hz**；Windows 10 受系统蓝牙驱动限制上限为 **20Hz**。
* **蓝牙 / 桥接硬件：** 需支持蓝牙 5.0 及以上以获得稳定低延迟体验；若追求主机级的 **133Hz** 无线回报率，强烈推荐搭配 **ESP32-S3 N16R8** 开发板。
* **虚拟手柄驱动** *（应用内自动检测并提供一键安装/修复）*：
  * [WinUHid](https://github.com/lurebat/WinUHid) — Xbox One、PS4、PS5 模拟及虚拟 HID 键鼠输出
  * [ViGEmBus](https://github.com/nefarius/ViGEmBus) — Xbox 360、PS4 模拟
  * [usbip-win2](https://github.com/vadimgrn/usbip-win2) — Switch 1、Switch 2 Pro 及 PS5 DualSense（含音频触觉）模拟

---

## ESP32-S3 N16R8 使用与选购指南

<p align="center">
  <img width="447" height="235" alt="ESP32-S3 N16R8 接口与刷机示意图" src="https://github.com/user-attachments/assets/6bb295fb-bc2c-4cb4-b859-ead65429ee64" />
</p>

### 固件烧录步骤
1. 按住 ESP32-S3 N16R8 开发板上的 **BOOT** 按键不放。
2. 保持按住 **BOOT**，用 USB-C 数据线将开发板的 **OTG 接口** 连接到电脑。
3. 在 Switch 2 Connect Modern 中打开 **设置 → 硬件 → ESP32-S3 桥接器 → 管理固件…**。
4. 点击 **安装** 并等待刷写完成。
5. 拔下开发板并重新插入电脑。
6. 此前通过系统蓝牙连接过的手柄，按一次 **SYNC** 同步键即可重新配对到 ESP32-S3。

### 选购避坑清单
1. 务必认准 **ESP32-S3 N16R8**（16MB Flash + 8MB PSRAM），**不要买** `N8R2`、`N8R8` 或普通 `ESP32`。
2. 普通使用建议选择板载 PCB 天线的 **ESP32-S3-WROOM-1**（插上即用）；仅在金属机箱屏蔽严重或需要外接天线时才选 **WROOM-1U**。
3. 确认开发板带有 **OTG USB 接口**（常见为双 Type-C 口设计），刷写固件和数据通信必须使用 OTG 口。

---

## Steam 输入推荐设置

由于本应用会模拟 Xbox、PlayStation 或 Switch 手柄，Steam 输入的默认覆盖设置可能导致按键被“二次交换”而错乱。建议按以下方式配置以保持游戏内键位提示一致：

1. 打开 **Steam → 设置 → 控制器 → 显示高级设置**。
2. 将 **对 Xbox 控制器启用 Steam 输入** 设为 **开启**。
3. 将 **PlayStation 控制器支持** 设为 **已启用** *（不要选“在未提供支持的游戏中启用”）*。
4. 之后直接在 Switch 2 Connect Modern 的 **设备 → 按键布局** 中切换 Xbox / Switch 布局即可。

---

## 校准指南

### 六轴陀螺仪校准
1. 将手柄平放在完全静止的水平桌面上，校准期间请勿触碰或移动。
2. 在 **设备** 或 **陀螺仪** 页面点击 **校准陀螺仪** 旁的 **校准** 按钮。
3. 等待倒计时完成，应用会自动计算并永久保存传感器偏置。

### 九轴磁力计校准
1. 在 **设备** 页面点击对应手柄卡片右下角的 **`···`** 菜单，选择 **校准磁力计**。
2. 手持手柄在空中持续做 **“8 字形”** 绕动 5–10 秒，尽量覆盖三个旋转轴向（[观看演示视频](https://youtu.be/J_cZnPcW-Yw)）。
3. 再次点击 **`···`** 菜单并选择 **停止磁力计校准**，即可保存磁场偏置数据。

---

## 从源码运行与打包

### 从源码运行
需在 Windows 上准备 **Python 3.11** 环境：

```powershell
pip install -r requirements.txt
python src/gui.py
```

也可直接双击运行 `RUN ME.bat`。旧版经典界面的配置文件与快捷方式会自动在现代 Qt 界面中加载。

> **架构说明：** 手柄发现、输入处理与虚拟模拟沿用上游模块路径；应用核心状态与服务位于 `src/app_core`，Fluent 现代界面位于 `src/ui_modern`。

### 打包 Windows 可执行文件
在 Python 3.11 环境中安装 `requirements.txt` 后运行：

```powershell
.\package.bat
```

* 如需附带控制台窗口与系统蓝牙诊断日志的版本，请运行 `.\package_with_log.bat`。
* 打包脚本会自动从上游官方 v3.5 发布包提取驱动安装器、ESP32-S3 固件与默认配置；如需离线构建，请设置环境变量 `SWITCH2CONNECT_UPSTREAM_EXE` 指向本地的 `Switch2Connect_v3.5.exe`。

---

## 上游项目与致谢

**Switch 2 Connect Modern** 是 **[TommyWabg/Switch2Connect](https://github.com/TommyWabg/Switch2Connect)** 的独立分支，而上游项目基于 **[Nadeflore/switch2-controllers](https://github.com/Nadeflore/switch2-controllers)** 深度演进而来。衷心感谢 TommyWabg 及所有上游贡献者为 Windows 平台 Switch 2 手柄生态做出的杰出贡献！

* 如需原版经典界面或 **Microsoft Store（微软商店）** 版本，请访问上游仓库 **[TommyWabg/Switch2Connect](https://github.com/TommyWabg/Switch2Connect)**。
* 如果想向 Switch 2 Connect 原作者表达感谢，可以通过 **[Ko-fi](https://ko-fi.com/tagayama)** 支持 TommyWabg。

### 开源项目与逆向研究致谢
* **[TommyWabg/Switch2Connect](https://github.com/TommyWabg/Switch2Connect)：** 上游 Switch 2 Connect 应用与 v3.5 核心引擎。
* **[Nadeflore/switch2-controllers](https://github.com/Nadeflore/switch2-controllers)：** Switch 2 手柄 PC 支持的奠基项目。
* **[TheFrano/joycon2py](https://github.com/TheFrano/joycon2py)、[german77/JoyconDriver](https://github.com/german77/JoyconDriver)、[darthcloud/BlueRetro](https://github.com/darthcloud/BlueRetro/issues/1249)：** 基础协议脚本与逆向资料。
* **[nefarius/ViGEmBus](https://github.com/nefarius/ViGEmBus)、[lurebat/WinUHid](https://github.com/lurebat/WinUHid)、[vadimgrn/usbip-win2](https://github.com/vadimgrn/usbip-win2)：** 虚拟手柄驱动后端。
* **[ndeadly/switch2_controller_research](https://github.com/ndeadly/switch2_controller_research)：** Switch 2 Pro 手柄虚拟模拟与有线输入转换逆向研究。
* **[dekuNukem/Nintendo_Switch_Reverse_Engineering](https://github.com/dekuNukem/Nintendo_Switch_Reverse_Engineering)、[mart1nro/joycontrol](https://github.com/mart1nro/joycontrol)：** Switch 1 Pro 手柄与 Joy-Con 模拟参考。
* **[LeonChrome/XinHeLianSheng-Pro2-Bridge](https://github.com/LeonChrome/XinHeLianSheng-Pro2-Bridge)：** ESP32-S3 N16R8 桥接、DualSense 音频触觉与 USBIP Switch 2 模拟灵感与参考。
* **[SundayMoments/DS5_Bridge](https://github.com/SundayMoments/DS5_Bridge)：** DualSense 音频端点 HID 描述符主要参考。
* **[JibbSmart/JoyShockLibrary](https://github.com/JibbSmart/JoyShockLibrary)：** Switch 1 Joy-Con 陀螺仪方向参考。
* **[RyanCopley/NSO-GameCube-Controller-Pairing-App](https://github.com/RyanCopley/NSO-GameCube-Controller-Pairing-App)：** NSO GameCube 手柄功能与 BLE 吞吐优化模式参考。
* **[DarkEslariate/m12-pro-support](https://github.com/DarkEslariate/Switch2Connect/tree/m12-pro-support)：** 魔派 Mobapad M12 Pro Joy-Con 支持。

## 开源协议

本项目基于 [GNU General Public License v3.0](LICENSE.md) 协议开源。
