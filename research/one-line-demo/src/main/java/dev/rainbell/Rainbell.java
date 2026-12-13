package dev.rainbell;

import net.minecraft.core.registries.Registries;
import net.minecraft.network.chat.Component;
import net.minecraft.sounds.SoundEvent;
import net.minecraft.world.item.CreativeModeTab;
import net.minecraft.world.item.Item;
import net.neoforged.bus.api.IEventBus;
import net.neoforged.fml.common.Mod;
import net.neoforged.neoforge.registries.DeferredHolder;
import net.neoforged.neoforge.registries.DeferredItem;
import net.neoforged.neoforge.registries.DeferredRegister;

@Mod(Rainbell.MOD_ID)
public final class Rainbell {
    public static final String MOD_ID = "rainbell";
    private static final DeferredRegister.Items ITEMS = DeferredRegister.createItems(MOD_ID);
    private static final DeferredRegister<SoundEvent> SOUNDS = DeferredRegister.create(Registries.SOUND_EVENT, MOD_ID);
    private static final DeferredRegister<CreativeModeTab> TABS = DeferredRegister.create(Registries.CREATIVE_MODE_TAB, MOD_ID);
    static final DeferredHolder<SoundEvent, SoundEvent> CHIME = SOUNDS.register("chime", id -> SoundEvent.createVariableRangeEvent(id));
    private static final DeferredItem<RainbellItem> BELL = ITEMS.registerItem("rainbell", RainbellItem::new, new Item.Properties().stacksTo(1));

    public Rainbell(IEventBus bus) {
        TABS.register("instruments", () -> CreativeModeTab.builder()
                .title(Component.translatable("itemGroup.rainbell"))
                .icon(() -> BELL.get().getDefaultInstance())
                .displayItems((parameters, output) -> output.accept(BELL.get()))
                .build());
        ITEMS.register(bus);
        SOUNDS.register(bus);
        TABS.register(bus);
    }
}
