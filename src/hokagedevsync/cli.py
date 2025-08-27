# Test
import typer
from .hokagedevsync import hokage_dev_sync_instance

app = typer.Typer()

app.command()(hokage_dev_sync_instance.run)
app.command("init")(hokage_dev_sync_instance.init)

if __name__ == "__main__":
    app()
