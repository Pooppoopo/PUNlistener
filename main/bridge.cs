using System;
using Python.Runtime;
public static class Bridge
{
public static event Action<string> OnLogLineRecieved;
 private static dynamic _logModule;
 private static Action<string> _KeepAliveCallback;
 public static void start(string scriptPath = "/data/local/tmp/log.sh")
{
if (!PythonEngine.IsInitialized)
{
 PythonEngine.Initialize();
 PythonEngine.BeginAllowThreads();
}
using (Py.GIL())
{
_logModule = Py.Import("head");
 _KeepAliveCallback = (line) =>
{
  OnLogLineRecieved?.Invoke(Line);
};

_logModule.start_stream(scriptPath, _KeepAliveCallback);
}
}
public static void Stop()
{
if (!PythonEngine.IsInitialized) return;
using (Py.GIL())
 {
_logModule?.stop_stream();
    }
  }
}
