/**
 * Arcadia Czech Section Breadcrumbs (3 Dec 2026).
 *
 * The Czech Republic is a standalone destination. Its two Prague articles are posts, so by default
 * their breadcrumb goes Home > Travel tips > article. This makes it Home > Czech hub > article for
 * those four posts (AR 8892, 8893; EN 8897, 8901) and shows the hub under its short name.
 * Covers Astra's visible trail and Yoast's BreadcrumbList schema. No URL is changed.
 * Additive: deactivate the snippet to restore the default breadcrumbs.
 */
if ( ! function_exists( 'arcadia_cz_hubs' ) ) {
	function arcadia_cz_hubs() {
		return array(
			8819 => 'السياحة في التشيك',
			8844 => 'Tourism in the Czech Republic',
		);
	}

	function arcadia_cz_posts() {
		return array( 8892 => 8819, 8893 => 8819, 8897 => 8844, 8901 => 8844 );
	}

	function arcadia_cz_trail_items( $items ) {
		if ( ! is_array( $items ) || count( $items ) < 2 ) {
			return $items;
		}
		$items = array_values( $items );
		$hubs  = arcadia_cz_hubs();
		$last  = count( $items ) - 1;
		foreach ( $hubs as $hub => $label ) {
			$full = get_the_title( $hub );
			if ( ! $full ) {
				continue;
			}
			foreach ( $items as $i => $html ) {
				if ( $i < $last && is_string( $html ) && false !== strpos( $html, $full ) ) {
					$items[ $i ] = str_replace( $full, $label, $html );
				}
			}
			if ( is_page( $hub ) ) {
				$items[ $last ] = $label;
			}
		}
		$posts = arcadia_cz_posts();
		$pid   = (int) get_queried_object_id();
		if ( is_singular( 'post' ) && isset( $posts[ $pid ] ) ) {
			$hub   = $posts[ $pid ];
			$items = array(
				$items[0],
				'<a href="' . esc_url( get_permalink( $hub ) ) . '">' . esc_html( $hubs[ $hub ] ) . '</a>',
				$items[ $last ],
			);
		}
		return $items;
	}

	function arcadia_cz_yoast_links( $links ) {
		if ( ! is_array( $links ) || count( $links ) < 2 ) {
			return $links;
		}
		$links = array_values( $links );
		$hubs  = arcadia_cz_hubs();
		foreach ( $links as $i => $link ) {
			if ( ! is_array( $link ) ) {
				continue;
			}
			foreach ( $hubs as $hub => $label ) {
				$same_id  = isset( $link['id'] ) && (int) $link['id'] === $hub;
				$same_url = isset( $link['url'] ) && untrailingslashit( (string) $link['url'] ) === untrailingslashit( (string) get_permalink( $hub ) );
				if ( $same_id || $same_url ) {
					$links[ $i ]['text'] = $label;
				}
			}
		}
		$posts = arcadia_cz_posts();
		$pid   = (int) get_queried_object_id();
		if ( is_singular( 'post' ) && isset( $posts[ $pid ] ) ) {
			$hub   = $posts[ $pid ];
			$links = array(
				$links[0],
				array(
					'url'  => get_permalink( $hub ),
					'text' => $hubs[ $hub ],
				),
				$links[ count( $links ) - 1 ],
			);
		}
		return $links;
	}
}
add_filter( 'astra_breadcrumb_trail_items', 'arcadia_cz_trail_items', 20 );
add_filter( 'wpseo_breadcrumb_links', 'arcadia_cz_yoast_links', 20 );
