import time
from typing import Optional


class Timer:
    """计时器类"""
    
    def __init__(self, name: str = "Timer"):
        self.name = name
        self.start_time: Optional[float] = None
        self.end_time: Optional[float] = None
        self.paused_time: float = 0  # 累计暂停时长
        self.pause_start: Optional[float] = None
        self.is_running = False
        self.is_paused = False
    
    def start(self) -> None:
        """开始计时"""
        if self.is_running:
            print(f"⚠️  {self.name} 已在运行中")
            return
        self.start_time = time.time()
        self.is_running = True
        self.is_paused = False
        self.paused_time = 0
        print(f"✅ {self.name} 已启动")
    
    def pause(self) -> None:
        """暂停计时"""
        if not self.is_running or self.is_paused:
            print(f"⚠️  {self.name} 未在运行或已暂停")
            return
        self.pause_start = time.time()
        self.is_paused = True
        print(f"⏸️  {self.name} 已暂停")
    
    def resume(self) -> None:
        """恢复计时"""
        if not self.is_paused:
            print(f"⚠️  {self.name} 未被暂停")
            return
        if self.pause_start is not None:
            self.paused_time += time.time() - self.pause_start
        self.is_paused = False
        print(f"▶️  {self.name} 已继续")
    
    def stop(self) -> float:
        """停止计时，返回总耗时（秒）"""
        if not self.is_running:
            print(f"⚠️  {self.name} 未启动")
            return 0
        
        self.end_time = time.time()
        self.is_running = False
        
        # 如果暂停状态，计算暂停时长
        if self.is_paused and self.pause_start is not None:
            self.paused_time += time.time() - self.pause_start
        
        elapsed = self.get_elapsed_time()
        print(f"⏹️  {self.name} 已停止，总耗时: {elapsed:.3f}秒")
        return elapsed
    
    def get_elapsed_time(self) -> float:
        """获取已执行的计时（不包括暂停时长）"""
        if self.start_time is None:
            return 0
        
        if not self.is_running:
            end = self.end_time or time.time()
        else:
            end = time.time()
        
        return end - self.start_time - self.paused_time
    
    def reset(self) -> None:
        """重置计时器"""
        self.start_time = None
        self.end_time = None
        self.paused_time = 0
        self.pause_start = None
        self.is_running = False
        self.is_paused = False
        print(f"🔄 {self.name} 已重置")
    
    def __str__(self) -> str:
        """返回格式化的计时信息"""
        elapsed = self.get_elapsed_time()
        minutes = int(elapsed // 60)
        seconds = elapsed % 60
        return f"{self.name}: {minutes}分{seconds:.3f}秒"


class CountdownTimer(Timer):
    """倒计时器"""
    
    def __init__(self, duration: float, name: str = "Countdown"):
        super().__init__(name)
        self.duration = duration  # 倒计时总时长（秒）
    
    def start(self) -> None:
        """开始倒计时"""
        super().start()
        print(f"⏱️  倒计时: {self.duration}秒")
    
    def get_remaining_time(self) -> float:
        """获取剩余时间"""
        elapsed = self.get_elapsed_time()
        remaining = self.duration - elapsed
        return max(0, remaining)
    
    def is_finished(self) -> bool:
        """检查倒计时是否完成"""
        return self.get_remaining_time() <= 0
    
    def __str__(self) -> str:
        """返回格式化的倒计时信息"""
        remaining = self.get_remaining_time()
        minutes = int(remaining // 60)
        seconds = remaining % 60
        status = "✅ 完成" if self.is_finished() else "⏱️  进行中"
        return f"{self.name}: {minutes}分{seconds:.3f}秒 {status}"


# 使用示例
if __name__ == "__main__":
    print("=" * 50)
    print("计时器示例")
    print("=" * 50)
    
    # 示例1: 基础计时器
    print("\n【示例1: 基础计时器】")
    timer = Timer("任务计时")
    timer.start()
    time.sleep(2)
    timer.pause()
    time.sleep(0.5)
    timer.resume()
    time.sleep(1)
    timer.stop()
    print(timer)
    
    # 示例2: 倒计时器
    print("\n【示例2: 倒计时器】")
    countdown = CountdownTimer(5, "剩余时间")
    countdown.start()
    for i in range(6):
        time.sleep(1)
        print(countdown)
    
    print("\n" + "=" * 50)
