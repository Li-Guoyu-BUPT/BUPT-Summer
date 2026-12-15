using System;
using System.Diagnostics;
using System.IO;
using System.Reflection;
using System.Windows.Forms;
class CampusWalk {
    [STAThread] static void Main() {
        try {
            var folder = Path.Combine(Path.GetTempPath(),"BUPT-Summer-CampusLife-6");
            Directory.CreateDirectory(folder);
            string path = Path.Combine(folder,"Campus.html");
            using (Stream data = Assembly.GetExecutingAssembly().GetManifestResourceStream("campus.html"))
            using (Stream file = File.Create(path)) data.CopyTo(file);
            Process.Start(new ProcessStartInfo(path) { UseShellExecute = true });
        } catch (Exception error) { MessageBox.Show(error.Message,"BUPT Summer"); }
    }
}
