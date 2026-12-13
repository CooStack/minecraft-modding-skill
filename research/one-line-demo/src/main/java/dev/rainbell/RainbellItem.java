package dev.rainbell;

import java.util.List;
import net.minecraft.ChatFormatting;
import net.minecraft.core.particles.ParticleTypes;
import net.minecraft.network.chat.Component;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.sounds.SoundSource;
import net.minecraft.world.InteractionHand;
import net.minecraft.world.InteractionResultHolder;
import net.minecraft.world.entity.Entity;
import net.minecraft.world.entity.player.Inventory;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.item.Item;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.item.TooltipFlag;
import net.minecraft.world.level.Level;

public final class RainbellItem extends Item {
    public RainbellItem(Properties properties) {
        super(properties);
    }

    @Override
    public void inventoryTick(ItemStack stack, Level level, Entity entity, int slot, boolean selected) {
        if (!(level instanceof ServerLevel server) || !(entity instanceof Player player) || player.isSpectator()) {
            return;
        }
        // 错开不同玩家的节拍。原版按背包分区传入槽号，副手与快捷栏的槽号会重叠。
        if ((player.tickCount + player.getId()) % 140 != 0 || player.getCooldowns().isOnCooldown(this)) {
            return;
        }
        if (stack != player.getOffhandItem() && (slot >= Inventory.getSelectionSize() || player.getInventory().getItem(slot) != stack)) {
            return;
        }
        if (server.isRainingAt(player.blockPosition()) && !player.isUnderWater()) {
            ring(server, player, 0.32F);
        }
    }

    @Override
    public InteractionResultHolder<ItemStack> use(Level level, Player player, InteractionHand hand) {
        if (level instanceof ServerLevel server && !player.isSpectator() && !player.getCooldowns().isOnCooldown(this)) {
            ring(server, player, 0.6F);
        }
        return InteractionResultHolder.sidedSuccess(player.getItemInHand(hand), level.isClientSide());
    }

    private void ring(ServerLevel level, Player player, float volume) {
        // 同类雨铃共用冷却，避免多只同时鸣响。只从服务端广播一次。
        player.getCooldowns().addCooldown(this, 32);
        level.playSound(null, player.blockPosition(), Rainbell.CHIME.get(), SoundSource.PLAYERS, volume, 1F);
        level.sendParticles(ParticleTypes.NOTE, player.getX(), player.getEyeY() + 0.35, player.getZ(), 0, 0.54, 0D, 0D, 1D);
    }

    @Override
    public void appendHoverText(ItemStack stack, TooltipContext context, List<Component> lines, TooltipFlag flag) {
        lines.add(Component.translatable("tooltip.rainbell.rainbell").withStyle(ChatFormatting.DARK_AQUA));
    }
}
