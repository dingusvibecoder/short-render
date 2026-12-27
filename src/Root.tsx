import React from 'react';
import {Composition} from 'remotion';
import {CartVid} from './cart/Full';
export const Root: React.FC = () => <Composition id="CartVid" component={CartVid} width={1080} height={1920} fps={30} durationInFrames={450} />;
